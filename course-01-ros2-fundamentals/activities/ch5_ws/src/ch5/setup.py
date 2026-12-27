from setuptools import find_packages, setup

package_name = 'ch5'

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
    description='Chapter 5 number publisher and counter exercise.',
    license='LicenseRef-NotSelected',
    entry_points={
        'console_scripts': [
            'number_counter = ch5.number_counter:main',
            'number_publisher = ch5.number_publisher:main',
        ],
    },
)
