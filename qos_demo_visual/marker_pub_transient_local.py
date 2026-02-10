#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, QoSReliabilityPolicy, QoSDurabilityPolicy, QoSHistoryPolicy

from visualization_msgs.msg import Marker
from geometry_msgs.msg import Point


class MarkerPubTransientLocal(Node):
    def __init__(self):
        super().__init__("marker_pub_transient_local")

        self.declare_parameter("topic", "/qos_demo/latched_marker")
        self.declare_parameter("frame_id", "base_link")

        topic = self.get_parameter("topic").get_parameter_value().string_value
        self.frame_id = self.get_parameter("frame_id").get_parameter_value().string_value

        self.qos = QoSProfile(
            history=QoSHistoryPolicy.KEEP_LAST,
            depth=1,
            reliability=QoSReliabilityPolicy.RELIABLE,
            durability=QoSDurabilityPolicy.TRANSIENT_LOCAL,
        )

        self.pub = self.create_publisher(Marker, topic, self.qos)
        self.published = False
        self.timer = self.create_timer(0.8, self.publish_once)

        self.get_logger().info(f"Publishing Marker ONCE on {topic} with TRANSIENT_LOCAL.")
        self.get_logger().info("No RViz, adicione Marker depois, e compare Durability Volatile vs Transient Local.")

    def publish_once(self):
        if self.published:
            return

        m = Marker()
        m.header.frame_id = self.frame_id
        m.header.stamp = self.get_clock().now().to_msg()
        m.ns = "qos_demo"
        m.id = 1
        m.type = Marker.SPHERE_LIST
        m.action = Marker.ADD

        m.scale.x = 0.35
        m.scale.y = 0.35
        m.scale.z = 0.35

        m.color.a = 1.0
        m.color.r = 0.2
        m.color.g = 1.0
        m.color.b = 0.2

        pts = []
        for i in range(18):
            p = Point()
            p.x = 0.8 + float(i) * 0.35
            p.y = 0.0
            p.z = 0.3
            pts.append(p)
        m.points = pts

        self.pub.publish(m)
        self.published = True
        self.get_logger().info("Marker published once.")

        self.timer.cancel()


def main():
    rclpy.init()
    node = MarkerPubTransientLocal()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
