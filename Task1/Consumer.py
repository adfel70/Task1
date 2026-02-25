import pika

# Establish a connection to RabbitMQ server
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Declare the queue (make sure it exists)
channel.queue_declare(queue='task_queue')

# Callback function to process the received message
def callback(ch, method, properties, body):
    print(f"Received: {body.decode()}")

# Start consuming messages from the queue
channel.basic_consume(queue='task_queue', on_message_callback=callback, auto_ack=True)

print('Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
