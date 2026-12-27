from setuptools import find_packages, setup

package_name = 'tester_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='danmc7',
    maintainer_email='adsdan21@gmail.com',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        	'test_pub1 = tester_py.PublisherTester:main',
        	'test_sub1 = tester_py.SubscriberTester:main',
            'test_stepspeed = tester_py.InputTester:main',
            'test_step = tester_py.MotorInput:main',
            'test_driver = tester_py.MotorDriver:main',
        ],
    },
)
