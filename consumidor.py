
import json
import os
import boto3

sqs = boto3.client(
    "sqs",
    endpoint_url="http://localhost:9324",
    region_name="us-east-1",
    aws_access_key_id="x",
    aws_secret_access_key="x"
)

url = sqs.get_queue_url(QueueName="guias")["QueueUrl"]

pid = os.getpid()

def processar(pedido):
    if "requisicaoId" not in pedido:
        raise ValueError("mensagem sem requisicaoId")

    print(
        f"[PID {pid}] Guia G-{pedido['requisicaoId']} "
        f"gerada para {pedido.get('hospital')}"
    )

print(f"Consumidor iniciado. PID={pid}")

while True:
    resposta = sqs.receive_message(
        QueueUrl=url,
        MaxNumberOfMessages=10,
        WaitTimeSeconds=10,
        MessageSystemAttributeNames=["ApproximateReceiveCount"]
    )

    for mensagem in resposta.get("Messages", []):
        try:
            pedido = json.loads(mensagem["Body"])
            processar(pedido)

            sqs.delete_message(
                QueueUrl=url,
                ReceiptHandle=mensagem["ReceiptHandle"]
            )

            print("Mensagem confirmada e removida.")

        except Exception as erro:
            print(
                f"Falhou: {erro}. "
                f"Tentativa: {mensagem.get('Attributes', {}).get('ApproximateReceiveCount')}"
            )
