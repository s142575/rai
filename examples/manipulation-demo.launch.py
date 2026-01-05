# Copyright (C) 2024 Robotec.AI
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    ExecuteProcess,
    IncludeLaunchDescription,
    TimerAction,  # これを追加
)
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    # Declare the game_launcher argument
    # game_launcher_arg = DeclareLaunchArgument(
    #     "game_launcher",
    #     default_value="",
    #     description="Path to the game launcher executable",
    # )

    # launch_game_launcher = ExecuteProcess(
    #     cmd=[
    #         LaunchConfiguration("game_launcher"),
    #         "-bg_ConnectToAssetProcessor=0",
    #     ],
    #     output="screen",
    # )

    launch_moveit = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                "src/examples/rai-manipulation-demo/Project/Examples/panda_moveit_config_demo.launch.py",
            ]
        )
    )

    # robotic_manipulationを遅延起動
    launch_robotic_manipulation_delayed = TimerAction(
        period=15.0,  # 15秒遅延（MoveItが完全に起動するまで待機）
        actions=[
            Node(
                package="robotic_manipulation",
                executable="robotic_manipulation",
                output="screen",
                parameters=[
                    {"use_sim_time": True},
                ],
                remappings=[
                    ('joint_states', '/isaac_joint_states'),  # これを追加
                ],
            )
        ]
    )

    launch_openset = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            [
                FindPackageShare("rai_bringup"),
                "/launch/openset.launch.py",
            ]
        ),
    )

    return LaunchDescription(
        [
            # game_launcher_arg,
            # launch_game_launcher,
            launch_openset,
            launch_moveit,
            launch_robotic_manipulation_delayed,  # 遅延版を使用
        ]
    )
