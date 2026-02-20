import asyncio
import os
from multiprocessing import Queue

from initialise import initialise_wifi, reset_wifi
from Radio.message_store import MessageStore
from Radio.radio import Radio

async def main():
    device = None
    try:
        print("Started")
        initialise_wifi()
        
        # read settings from file
        config = open("config.txt", "r", encoding="UTF-8")
        device_id = config.readline().split(":")[1].strip("\n")
        interface = config.readline().split(":")[1].strip("\n")
        channel = config.readline().split(":")[1].strip("\n")
        initial_port = config.readline().split(":")[1].strip("\n")
        config.close()

        send_queue = MessageStore()
        receive_queue = Queue()

        radio = Radio(send_queue,
                    receive_queue,
                    device_id,
                    channel,
                    initial_port,
                    interface, )

        while True:
            await asyncio.sleep(1)
    except asyncio.CancelledError:
        print("Cancelling")
        device.stop()
        reset_wifi()


if __name__ == "__main__":
    try:
        print("Running")
        task = asyncio.run(main())
    except KeyboardInterrupt:
        print("Ending run")
        print("Goodbye")