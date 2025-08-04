from autogen_agentchat.agents import CodeExecutorAgent
import asyncio
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from autogen_agentchat.messages import TextMessage
from autogen_core import CancellationToken
import os

async def main():
    # Set Docker host for Windows Docker Desktop
    os.environ['DOCKER_HOST'] = 'npipe:////./pipe/docker_engine'
    
    docker = DockerCommandLineCodeExecutor(
        image="python:3.10-slim",  # Specify the Docker image
        work_dir='tmp',
        timeout=120
    )

    code_executor_agent = CodeExecutorAgent(
        name = 'CodeExecutorAgent',
        code_executor=docker,
    )

    task = TextMessage(
        content='''Here is the code 
```python
print("hello world")
```
        
```python
print("hello world 2")
```
    ''',
    source='user'
    )

    await docker.start()

    result = await code_executor_agent.on_messages(
        messages=[task],
        cancellation_token=CancellationToken()
    )

    print("The result is",result)

    await docker.stop()
    

if (__name__=='__main__'):
    asyncio.run(main())