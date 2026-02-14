from setuptools import setup, find_packages

setup(
    name="iflow-mcp_prism-shadow-context9",
    version="0.1.0",
    packages=find_packages(include=["context9*"]),
    python_requires=">=3.10",
    install_requires=[
        "mcp>=1.0.0",
        "fastmcp>=0.1.0",
        "requests>=2.31.0",
        "urllib3>=2.0.0",
        "pyyaml>=6.0",
        "python-dotenv>=1.0.0",
        "uvicorn>=0.40.0",
        "loguru>=0.7.0",
        "starlette>=0.27.0",
        "fastapi>=0.115.0",
        "pydantic>=2.0.0",
        "sqlalchemy>=2.0.0",
        "python-jose[cryptography]>=3.3.0",
        "passlib[bcrypt]>=1.7.4",
        "bcrypt>=4.0.0",
        "cryptography>=42.0.0",
        "python-multipart>=0.0.9",
        "aiohttp>=3.9.0",
    ],
    entry_points={
        "console_scripts": [
            "iflow-mcp_prism-shadow-context9=context9.server:main",
        ],
    },
)