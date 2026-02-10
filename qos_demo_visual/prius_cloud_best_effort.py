#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSDurabilityPolicy, QoSHistoryPolicy

from sensor_msgs.msg import PointCloud2


class PriusCloudBestEffortPub(Node):
    def __init__(self):
        super().__init__("prius_cloud_best_effort_pub")

        self.declare_parameter("in_topic", "/prius/center_laser/scan")
        self.declare_parameter("out_topic", "/qos_demo/points")
        self.declare_parameter("in_reliability", "reliable")
        self.declare_parameter("out_reliability", "best_effort")

        in_topic = self.get_parameter("in_topic").get_parameter_value().string_value
        out_topic = self.get_parameter("out_topic").get_parameter_value().string_value
        in_rel_s = self.get_parameter("in_reliability").get_parameter_value().string_value.strip().lower()
        out_rel_s = self.get_parameter("out_reliability").get_parameter_value().string_value.strip().lower()

        in_rel = QoSReliabilityPolicy.RELIABLE if in_rel_s == "reliable" else QoSReliabilityPolicy.BEST_EFFORT
        out_rel = QoSReliabilityPolicy.RELIABLE if out_rel_s == "reliable" else QoSReliabilityPolicy.BEST_EFFORT

        self.sub_qos = QoSProfile(
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=10,
            reliability=in_rel,
            durability=QoSDurabilityPolicy.VOLATILE,
        )

        self.pub_qos = QoSProfile(
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=5,
            reliability=out_rel,
            durability=QoSDurabilityPolicy.VOLATILE,
        )

        self.pub = self.create_publisher(PointCloud2, out_topic, self.pub_qos)
        self.sub = self.create_subscription(PointCloud2, in_topic, self.cb, self.sub_qos)

        self.count_in = 0
        self.count_out = 0
        self.timer = self.create_timer(1.0, self.on_timer)

        self.get_logger().info(f"IN  topic: {in_topic}")
        self.get_logger().info(f"OUT topic: {out_topic}")
        self.get_logger().info(f"IN  reliability: {in_rel_s}")
        self.get_logger().info(f"OUT reliability: {out_rel_s} (isso vai quebrar RViz se ele estiver em RELIABLE)")

    def cb(self, msg: PointCloud2):
        self.count_in += 1
        self.pub.publish(msg)
        self.count_out += 1

    def on_timer(self):
        self.get_logger().info(f"in: {self.count_in}, out: {self.count_out}")


def main():
    rclpy.init()
    node = PriusCloudBestEffortPub()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
