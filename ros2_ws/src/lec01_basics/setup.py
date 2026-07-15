from setuptools import find_packages, setup

package_name = 'lec01_basics'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jaebeom',
    maintainer_email='l.jaebeom@gmail.com',
    description='1차시: ROS2 프로그래밍 기초 - 최소 노드와 타이머 콜백 연습',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'hello_node = lec01_basics.hello_node:main',
            'simple_timer_node = lec01_basics.simple_timer_node:main',
        ],
    },
)
