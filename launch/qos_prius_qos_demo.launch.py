from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    consumer_sub_rel = LaunchConfiguration("consumer_sub_rel")

    return LaunchDescription(
        [
            DeclareLaunchArgument(
                "consumer_sub_rel",
                default_value="reliable",
                description="reliable (quebra) ou best_effort (corrige) para o consumer",
            ),

            Node(
                package="qos_demo_visual",
                executable="prius_cloud_best_effort_pub",
                name="prius_cloud_best_effort_pub",
                output="screen",
                parameters=[
                    {"in_topic": "/prius/center_laser/scan"},
                    {"out_topic": "/qos_demo/points"},
                    {"in_reliability": "reliable"},
                    {"out_reliability": "best_effort"},
                ],
            ),

            Node(
                package="qos_demo_visual",
                executable="prius_cloud_consumer",
                name="prius_cloud_consumer",
                output="screen",
                parameters=[
                    {"in_topic": "/qos_demo/points"},
                    {"out_topic": "/qos_demo/points_fixed"},
                    {"sub_reliability": consumer_sub_rel},
                ],
            ),

            Node(
                package="qos_demo_visual",
                executable="marker_pub_transient_local",
                name="marker_pub_transient_local",
                output="screen",
                parameters=[
                    {"topic": "/qos_demo/latched_marker"},
                    {"frame_id": "base_link"},
                ],
            ),
        ]
    )
