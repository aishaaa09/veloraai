from groq import Groq

API_KEY = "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"

client = Groq(api_key=API_KEY)

email_ricevuta = """
Oggetto: Richiesta informazioni prodotti
Da: mario.rossi@azienda.it

Buongiorno,
vorrei ricevere informazioni sui vostri servizi e un eventuale preventivo.
Resto in attesa di un vostro riscontro.
Cordiali saluti,
Mario Rossi
"""

print("Sto chiamando l'AI...")

risposta = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "user",
            "content": f"""Sei un assistente commerciale professionale italiano.
Genera una risposta email professionale a questa email ricevuta:

{email_ricevuta}

Rispondi in italiano, in modo cordiale e professionale."""
        }
    ]
)

print("\n--- RISPOSTA GENERATA ---\n")
print(risposta.choices[0].message.content)