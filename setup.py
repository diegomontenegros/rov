from setuptools import find_packages, setup
from glob import glob
import os

package_name = 'rov'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join("share", package_name,'launch'), glob("launch/*.launch.py")), #
        (os.path.join("share", package_name,'config'), glob("config/*.yaml")),
    ],
    install_requires=['setuptools', 'numpy', 'pandas', 'ezdxf'],
    zip_safe=True,
    maintainer='diego',
    maintainer_email='diego.montenegro@eia.edu.co',
    description='TODO: Package description',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'joy_bridge_node = rov.joy_bridge_node:main',
            'merge_twist_with_button = rov.merge_twist_with_button:main',
        ],
    },
)
