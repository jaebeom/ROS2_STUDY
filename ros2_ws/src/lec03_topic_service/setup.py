from setuptools import find_packages, setup

package_name = 'lec03_topic_service'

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
    description='3차시: 토픽(방송) & 서비스(질의응답) 통신 구현 연습',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'status_publisher = lec03_topic_service.status_publisher:main',
            'status_subscriber = lec03_topic_service.status_subscriber:main',
            'position_server = lec03_topic_service.position_server:main',
            'position_client = lec03_topic_service.position_client:main',
        ],
    },
)
