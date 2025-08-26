import os

from ament_index_python.packages import get_package_share_directory

from launch import LaunchDescription
from launch.actions import PushLaunchConfigurations, PopLaunchConfigurations, DeclareLaunchArgument, ExecuteProcess, TimerAction, OpaqueFunction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.actions import SetParameter
from launch_ros.actions import ComposableNodeContainer
from launch_ros.actions import LoadComposableNodes
from launch_ros.descriptions import ComposableNode


def launch_setup(context, *args, **kwargs):

    return [
        # PushLaunchConfigurations(),
        # rectification_container,
        # PopLaunchConfigurations(),
        # PushLaunchConfigurations(),
        # load_composable_nodes,
        # PopLaunchConfigurations(),
        TimerAction(
            period=LaunchConfiguration('bag_start_delay'),
            actions=[
                ExecuteProcess(
                    cmd=[
                        'ros2', 'bag', 'play',
                        LaunchConfiguration('bag_file').perform(context), '-r',
                        LaunchConfiguration('rate'), '--remap',
                        '/spot1/ouster/front/points:=' +
                        LaunchConfiguration('namespace').perform(context) +
                        '/pointcloud',

                        '/spot1/gps/ublox_gps_node/fix:=' +
                        LaunchConfiguration('namespace').perform(context) +
                        '/gps/fix',

                        '/spot1/ouster/front/imu:=' +
                        LaunchConfiguration('namespace').perform(context) +
                        '/imu/data',

                        '/spot1/odom:=' +
                        LaunchConfiguration('namespace').perform(context) +
                        '/odom',
                    ],
                    name='bag',
                    output='screen',
                )
            ]),
    ]


def generate_launch_description():
    SetParameter(name='use_sim_time', value=False),

    return LaunchDescription([
        DeclareLaunchArgument('bag_file', default_value='', description=''),
        DeclareLaunchArgument('namespace', default_value='/r0',
                              description=''),
        DeclareLaunchArgument('rate', default_value='1.0', description=''),
        DeclareLaunchArgument('bag_start_delay',
                              default_value='5.0',
                              description=''),
        OpaqueFunction(function=launch_setup)])
