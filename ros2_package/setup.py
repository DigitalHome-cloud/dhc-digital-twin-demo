from setuptools import setup

package_name = 'smarthome_twin'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/demo.launch.py']),
        ('share/' + package_name + '/config', ['config/devices.yaml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='DigitalHome.Cloud',
    maintainer_email='info@digitalhome.cloud',
    description='ROS 2 bridge for Webots smart-home digital twin',
    license='MIT',
    entry_points={
        'console_scripts': [
            'device_bridge = smarthome_twin.device_bridge:main',
        ],
    },
)
