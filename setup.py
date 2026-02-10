from setuptools import setup

package_name = "qos_demo_visual"

setup(
    name=package_name,
    version="0.2.0",
    packages=[package_name],
    data_files=[
        ("share/ament_index/resource_index/packages", ["resource/qos_demo_visual"]),
        ("share/" + package_name, ["package.xml"]),
        ("share/" + package_name + "/launch", ["launch/qos_prius_qos_demo.launch.py"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Marcus Vinicius",
    maintainer_email="marcus@example.com",
    description="QoS visual demo using OSRF Prius sim topics (PointCloud2) in ROS 2 Foxy.",
    license="Apache-2.0",
    tests_require=["pytest"],
    entry_points={
        "console_scripts": [
            "prius_cloud_best_effort_pub = qos_demo_visual.prius_cloud_best_effort:main",
            "prius_cloud_consumer = qos_demo_visual.prius_cloud_consumer:main",
            "marker_pub_transient_local = qos_demo_visual.marker_pub_transient_local:main",
        ],
    },
)
