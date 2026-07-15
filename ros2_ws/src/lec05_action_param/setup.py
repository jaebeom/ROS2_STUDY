import os
from glob import glob

from setuptools import find_packages, setup

package_name = 'lec05_action_param'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        # YAML 설정 파일도 공유 공간으로 복사
        (os.path.join('share', package_name, 'config'),
            glob(os.path.join('config', '*.yaml'))),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='jaebeom',
    maintainer_email='l.jaebeom@gmail.com',
    description='5차시: 액션(장시간 작업) & 파라미터(런타임 설정) 연습',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'count_action_server = lec05_action_param.count_action_server:main',
            'count_action_client = lec05_action_param.count_action_client:main',
            'param_node = lec05_action_param.param_node:main',
        ],
    },
)
