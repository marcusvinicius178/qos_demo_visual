#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSDurabilityPolicy, QoSHistoryPolicy

from sensor_msgs.msg import PointCloud2


class PriusCloudConsumer(Node):
    def __init__(self):
        super().__init__("prius_cloud_consumer")

        self.declare_parameter("in_topic", "/qos_demo/points")
        self.declare_parameter("out_topic", "/qos_demo/points_fixed")

        # propositalmente errado para a aula
        self.declare_parameter("sub_reliability", "reliable")

        in_topic = self.get_parameter("in_topic").get_parameter_value().string_value
        out_topic = self.get_parameter("out_topic").get_parameter_value().string_value
        sub_rel_s = self.get_parameter("sub_reliability").get_parameter_value().string_value.strip().lower()

        sub_rel = QoSReliabilityPolicy.RELIABLE if sub_rel_s == "reliable" else QoSReliabilityPolicy.BEST_EFFORT

        self.sub_qos = QoSProfile(
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=10,
            reliability=sub_rel,
            durability=QoSDurabilityPolicy.VOLATILE,
        )

        self.pub_qos = QoSProfile(
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=5,
            reliability=QoSReliabilityPolicy.RELIABLE,
            durability=QoSDurabilityPolicy.VOLATILE,
        )

        self.pub = self.create_publisher(PointCloud2, out_topic, self.pub_qos)
        self.sub = self.create_subscription(PointCloud2, in_topic, self.cb, self.sub_qos)

        self.count_in = 0
        self.count_out = 0
        self.timer = self.create_timer(1.0, self.on_timer)

        self.get_logger().info(f"IN  topic: {in_topic}")
        self.get_logger().info(f"OUT topic: {out_topic}")
        self.get_logger().info(f"Subscriber reliability: {sub_rel_s} (se estiver errado, fica tudo 0)")
        self.get_logger().info("Quando corrigir para best_effort e rebuildar, /qos_demo/points_fixed aparece.")

    def cb(self, msg: PointCloud2):
        self.count_in += 1
        self.pub.publish(msg)
        self.count_out += 1

    def on_timer(self):
        self.get_logger().info(f"received: {self.count_in}, republished: {self.count_out}")


def main():
    rclpy.init()
    node = PriusCloudConsumer()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
