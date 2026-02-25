import pika

# Connect to RabbitMQ server
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Declare a queue (this will create a queue if it doesn't exist)
channel.queue_declare(queue='task_queue')


# Send a message to the queue
message = "Hello from the producer!"
channel.basic_publish(
    exchange='',
    routing_key='task_queue',  # Queue name
    body=message
)

print(f"Sent: {message}")

# Close the connection
connection.close()





