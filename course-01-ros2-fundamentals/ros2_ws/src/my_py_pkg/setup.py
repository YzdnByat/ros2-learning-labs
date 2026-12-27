from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Yazdan Bayat',
    maintainer_email='yazdan@todo.todo',
    description='ROS 2 Python learning nodes for topics, services and parameters.',
    license='LicenseRef-NotSelected',
    entry_points={
        'console_scripts': [
            'add_two_ints_client = my_py_pkg.add_two_ints_client:main',
            'add_two_ints_client_no_oop = my_py_pkg.add_two_ints_client_no_oop:main',
            'add_two_ints_server = my_py_pkg.add_two_ints_server:main',
            'battery_node = my_py_pkg.battery_node:main',
            'hw_status_publisher = my_py_pkg.hardware_status_publisher:main',
            'led_panel_states = my_py_pkg.led_panel:main',
            'number_counter = my_py_pkg.number_counter:main',
            'number_publisher = my_py_pkg.number_publisher:main',
            'py_node = my_py_pkg.my_first_node:main',
            'reset_counter_client = my_py_pkg.reset_counter_client:main',
            'robot_news_station = my_py_pkg.robot_news_station:main',
            'smartphone = my_py_pkg.smartphone:main',
        ],
    },
)
