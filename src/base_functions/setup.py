from setuptools import find_packages, setup

package_name = 'base_functions'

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
            'base_posInput  = base_functions.InputPos:main',
            'base_posDriver = base_functions.PositionDriver:main',
            'base_PIDDriver = base_functions.PIDDriver:main',
        ],
    },
)
