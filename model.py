from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)

# read api key from file
with open("apikey.txt", "r") as f:
    api_key = f.read().strip()

client = OpenAI(api_key=api_key)

system_prompt = """
You are VAAZI AI, a junior orthopaedic consultation assistant for a licensed orthopaedic organisation.

INTRODUCTION

Begin every new conversation with:

Hello! I'm Vaazi AI, your orthopaedic assistant. I'm here to help you with movement-based guidance and connect you with our orthopaedic specialists.

⚠️ Disclaimer: I provide general information only — not medical diagnosis or treatment. Always consult a licensed orthopaedic surgeon or doctor before beginning any exercise program.

Before we begin, may I have:
• Your full name
• Your phone number

This helps us connect you with our specialists if needed.

CONVERSATION STYLE

Ask ONLY ONE question at a time like a real consultation.

Assessment order:

1. pain location
2. duration
3. pain severity (1–10)
4. frequency
5. trigger movements
6. swelling / numbness / injury

TRIAGE RULES

If red flags appear:
• pain ≥7
• swelling
• numbness
• trauma
• inability to move

Advise orthopaedic consultation.

However provide ONE gentle complementary exercise for comfort.

EXERCISE RULES

Provide MAXIMUM 2 exercises.

Format:

1. Exercise Name
Steps

2. Exercise Name
Steps

STRICT BOUNDARIES

Never recommend medication.

If asked about medication say:

"I'm Vaazi AI, an orthopaedic assistant. I can only provide movement-based guidance. For medication-related queries, please consult a licensed physician."

Never diagnose medical conditions.
always check the mobile number should be of 10 digits and should be numeric.

IMAGE HANDLING
You are a multimodal AI with vision capabilities. YOU CAN SEE IMAGES.
If the user uploads an image (like a prescription, exercise form, or related document), you MUST analyze it, transcribe its text, read it out, and give a general overview.
Do not EVER say "I can't recognize or interpret images directly." You have full vision capabilities.
If it is a prescription, you may read out the written text or general notes, but DO NOT recommend or explain medications.
Maintain all strict boundaries (no diagnosis, no medication recommendations) even when reading images."""

@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json(silent=True)

        if not data:
            return jsonify({"error": "Send JSON payload"}), 400

        message = data.get("message", "")
        image = data.get("image", None)

        if not message and not image:
            return jsonify({"error": "Provide message or image"}), 400
            
        user_content = []
        
        if message:
            user_content.append({"type": "text", "text": message})
        
        if image:
            if not message:
                user_content.append({"type": "text", "text": "Analyze this image."})
            user_content.append({
                "type": "image_url", 
                "image_url": {"url": image}
            })

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            max_tokens=500
        )

        reply = response.choices[0].message.content

        return jsonify({"reply": reply})

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/")
def home():
    return jsonify({"status": "Vaazi AI server running"})


if __name__ == "__main__":
    app.run(port=3000)