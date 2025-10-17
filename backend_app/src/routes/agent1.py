from flask import Blueprint, request, jsonify
import json
import uuid

agent1_bp = Blueprint('agent1', __name__)

@agent1_bp.route('/generate_brief', methods=['POST'])
def generate_brief():
    data = request.get_json(silent=True)

    if data is None:
        return jsonify({"error": "Request body is empty or not valid JSON"}), 400
    
    # The original check for 'niche' is still valid, but we'll keep it simple for now
    # and rely on the next check to catch missing 'niche'
    # if not data or "niche" not in data:
    if not isinstance(data, dict) or "niche" not in data:
        return jsonify({"error": "Missing 'niche' key in JSON payload"}), 400

    niche = data['niche']

    if not niche:
        return jsonify({"error": "Niche cannot be empty"}), 400

    # --- Step 1: Market Analysis and Creative Brief Generation (Simulated) ---
    if "Emerging Tech Icons" in niche:
        creative_brief = {
            "niche": niche,
            "product_type": "Vector Icon Pack (SVG, PNG, AI, EPS)",
            "target_audience": "Tech Companies, VCs, Startups, UX/UI Designers",
            "style_aesthetic": "Modern, Minimalist, Geometric, Clean Line Art",
            "key_concepts": [
                "AI", "VR/AR", "Quantum Computing", "Blockchain",
                "Metaverse", "Sustainable Tech", "Neural Networks", "Robotics"
            ],
            "market_gap_score": 8,
            "demand_score": 10,
            "supply_score": 2,
            "product_count": 50,
            "output_formats": ["SVG", "PNG", "AI", "EPS"]
        }
    else:
        creative_brief = {
            "niche": niche,
            "product_type": "Digital Product",
            "target_audience": "General",
            "style_aesthetic": "Modern",
            "key_concepts": [niche],
            "market_gap_score": 5,
            "demand_score": 5,
            "supply_score": 5,
            "product_count": 20,
            "output_formats": ["PNG", "JPG"]
        }

    brief_id = "BRIEF-" + str(uuid.uuid4())[:8].upper()
    creative_brief["brief_id"] = brief_id
    
    return jsonify({
        "status": "success",
        "brief_id": brief_id,
        "creative_brief": creative_brief
    })

