from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# ------------------------------
# Enhanced Agricultural Knowledge Base
# ------------------------------
responses = {
    # General Greetings
    "hello": "Hello! I’m your AgriBot 🌾. Ask me anything about crops, fertilizers, or pest control!",
    "hi": "Hi there! 👋 I’m AgriBot. How can I help you today?",
    "how are you": "I'm doing great, thank you! How's your farm doing today?",

    # Crop Information
    "wheat": "🌾 Wheat grows best in cool, dry climates with moderate rainfall. Ideal temperature: 10–25°C. Use urea and DAP fertilizers for better yield.",
    "rice": "🌾 Rice requires a warm and humid climate with plenty of water. Ideal temperature: 20–37°C. Use nitrogen-rich fertilizers and maintain flooded fields.",
    "maize": "🌽 Maize needs a warm climate (21–27°C) and well-drained soil. Use NPK 10:26:26 fertilizer and control pests using neem oil spray.",
    "sugarcane": "🍬 Sugarcane grows well in tropical climates with plenty of sunlight and rainfall. Apply nitrogen and phosphorus fertilizers regularly.",
    "cotton": "🧵 Cotton needs a warm climate (25–35°C) and well-drained soil. Use NPK fertilizers and control bollworms with biological pesticides.",
    "millet": "🌾 Millets are drought-tolerant and grow well in dry regions. Use organic compost and minimal fertilizers.",
    "barley": "🍺 Barley thrives in cool climates. Use phosphatic fertilizers and control aphids using neem-based insecticides.",
    "soybean": "🌱 Soybean prefers warm climates (20–30°C) and moderate rainfall. Use Rhizobium inoculant and apply potash for healthy plants.",
    "groundnut": "🥜 Groundnuts need sandy loam soil with good drainage. Apply gypsum and control leaf miner pests using neem oil spray.",
    "sunflower": "🌻 Sunflower grows in slightly warm climates with well-drained soil. Use NPK 15:15:15 and protect from aphids using soap spray.",
    "banana": "🍌 Banana needs warm, humid conditions. Use potassium-rich fertilizers and control nematodes using organic pesticides.",
    "tomato": "🍅 Tomato grows in mild climates (20–30°C). Use NPK fertilizers and control whiteflies and aphids using neem extract.",
    "potato": "🥔 Potato thrives in cool climates (10–20°C). Use phosphorus-rich fertilizers and control late blight with copper-based fungicides.",
    "onion": "🧅 Onion needs cool weather for growth and warm weather for bulb formation. Apply DAP and urea, and control thrips using neem oil spray.",
    "chili": "🌶 Chili needs warm climates (20–35°C). Use NPK and organic manure. Control fruit borers with biological control methods.",
    "cabbage": "🥬 Cabbage prefers cool, moist climates. Use nitrogen-rich fertilizers and control aphids using garlic-chili spray.",
    "carrot": "🥕 Carrot grows well in cool climates. Apply compost and superphosphate. Control nematodes using crop rotation.",
    "paddy": "🌾 Paddy is the main crop for rice fields. Requires standing water and nitrogen fertilizers. Protect from stem borers using Trichogramma cards.",

    # Fertilizers
    "fertilizer": "Use NPK-based fertilizers: Nitrogen for growth, Phosphorus for roots, and Potassium for fruit/seed quality. Apply as per soil test results.",
    "organic fertilizer": "Use compost, farmyard manure (FYM), and vermicompost for sustainable farming.",
    "nitrogen": "Nitrogen promotes green leafy growth. Use Urea or Ammonium sulfate, but avoid overuse.",
    "phosphorus": "Phosphorus supports root and flower development. Use DAP or Single Super Phosphate.",
    "potassium": "Potassium improves disease resistance and fruit quality. Use MOP (Muriate of Potash).",

    # Pests and Control
    "pest": "Common pests include aphids, whiteflies, stem borers, and caterpillars. Use neem-based biopesticides or integrated pest management (IPM).",
    "aphid": "Aphids suck plant sap — control them using neem oil spray or soap water solution.",
    "whitefly": "Whiteflies cause yellowing — use sticky traps and neem-based insecticides.",
    "bollworm": "Bollworms damage cotton and tomato — use Trichogramma cards or neem seed extract.",
    "stem borer": "Stem borers affect rice and maize — flood fields and use pheromone traps.",
    "fruit borer": "Fruit borers damage tomato, brinjal, and chili — use biological controls like Bacillus thuringiensis (Bt).",
    "nematode": "Nematodes affect roots — use crop rotation and organic soil amendments.",
    "fungus": "For fungal infections, use copper oxychloride or Mancozeb sprays.",
    "mite": "Mites cause leaf curling — use neem oil spray and maintain field hygiene.",

    # Soil and Irrigation
    "soil": "Soil health is vital. Test soil pH regularly and add organic matter like compost or green manure.",
    "irrigation": "Use drip or sprinkler irrigation to save water and ensure efficient crop growth.",
    "drip": "Drip irrigation is best for water conservation and efficient fertilizer application.",
    "rainfall": "Rain-fed crops need good drainage. Avoid waterlogging by creating raised beds.",

    # General Agriculture Tips
    "weather": "Monitor weather forecasts to plan irrigation and pest control effectively.",
    "seed": "Use certified, disease-free seeds for better yield.",
    "harvest": "Harvest crops at maturity to maintain quality and yield.",
    "storage": "Store grains in cool, dry places and use neem leaves to prevent insects."
}

# ------------------------------
# Flask Routes
# ------------------------------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_msg = request.json["msg"].lower()
    reply = "Sorry, I don’t understand that yet. Please ask about crops, fertilizers, or pest control 🌿."
    for key in responses:
        if key in user_msg:
            reply = responses[key]
            break
    return jsonify({"reply": reply})


# ------------------------------
# Run Flask App
# ------------------------------
if __name__ == "_main_":
    app.run(debug=True)
