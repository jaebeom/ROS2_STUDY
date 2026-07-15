import os
from glob import glob

from setuptools import find_packages, setup

package_name = 'lec04_executor_launch'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # launch 파일을 공유 공간으로 복사해야 ros2 launch 가 찾을 수 있다
        (os.path.join('share', package_name, 'launch'),
            glob(os.path.join('launch', '*.launch.py'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jaebeom',
    maintainer_email='l.jaebeom@gmail.com',
    description='4차시: Executor/콜백그룹과 Launch 파일 연습',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'blocking_demo = lec04_executor_launch.blocking_demo:main',
            'multithread_demo = lec04_executor_launch.multithread_demo:main',
        ],
    },
)
