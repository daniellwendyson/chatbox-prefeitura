from openai import OpenAI
import time
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Upload
file = client.files.create(
    file=open("data.jsonl", "rb"),
    purpose="fine-tune"
)

print("Arquivo enviado:", file.id)

# Criar job
job = client.fine_tuning.jobs.create(
    training_file=file.id,
    model="gpt-3.5-turbo-1106"
)

print("Job criado:", job.id)

# Monitorar
while True:

    status = client.fine_tuning.jobs.retrieve(job.id)

    print("Status:", status.status)

    # Mostra erro se falhar
    if status.status == "failed":
        print("\n❌ ERRO DETALHADO:")
        print(status.error)
        break

    if status.status == "succeeded":
        print("\n✅ SUCESSO!")
        print("Modelo:", status.fine_tuned_model)
        break

    time.sleep(20)