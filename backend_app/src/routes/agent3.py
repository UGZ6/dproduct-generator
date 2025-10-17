from flask import Blueprint, request, jsonify
import os
import time
from src.storage.r2_manager import R2StorageManager
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv(os.path.join(os.path.dirname(__file__), '..', '..', '.env'))

agent3_bp = Blueprint('agent3', __name__)

# Initialize R2 Manager (using environment variables)
# NOTE: In a real application, you might want to initialize this outside the Blueprint
# and pass it to the app context, but for simplicity, we initialize it here.
try:
    r2_manager = R2StorageManager(
        endpoint_url=os.getenv("R2_ENDPOINT_URL"),
        access_key_id=os.getenv("R2_ACCESS_KEY_ID"),
        secret_access_key=os.getenv("R2_SECRET_ACCESS_KEY"),
        bucket_name=os.getenv("R2_BUCKET_NAME")
    )
except Exception as e:
    # This will catch errors if environment variables are not set, which is expected during development
    # We will use a simulated manager instead.
    print(f"R2 Manager initialization failed: {e}. Using simulated storage.")
    r2_manager = None


@agent3_bp.route('/start_production', methods=['POST'])
def start_production():
    """
    Agent 3: Production & Automation Agent.
    Takes a Creative Brief and simulates the product generation and storage process.
    """
    data = request.get_json()
    creative_brief = data.get('creative_brief')
    brief_id = data.get('brief_id')

    if not creative_brief or not brief_id:
        return jsonify({"error": "Creative brief and brief_id are required"}), 400

    # --- Step 1: Product Generation (Simulated) ---
    # In a real app, this would involve:
    # 1. Calling Agent 2 (Prompt Architect) to get the final prompts (not implemented yet)
    # 2. Calling an Image/Vector API (e.g., Midjourney, DALL-E) to generate the product files.
    
    # Simulation: Generate a list of product files
    product_files = []
    product_count = creative_brief.get("product_count", 20)
    
    # Create dummy files to simulate product output
    temp_dir = f"/tmp/product_{brief_id}"
    os.makedirs(temp_dir, exist_ok=True)
    
    for i in range(1, product_count + 1):
        file_name = f"icon_{i}.svg"
        file_path = os.path.join(temp_dir, file_name)
        
        # Write a dummy SVG content to the file
        dummy_svg_content = f'<svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="{i}" fill="none" stroke="black"/></svg>'
        with open(file_path, 'w') as f:
            f.write(dummy_svg_content)
            
        product_files.append(file_path)

    # --- Step 2: Storage & Automation (Upload to R2) ---
    uploaded_files = []
    
    if r2_manager:
        for file_path in product_files:
            object_name = f"products/{brief_id}/{os.path.basename(file_path)}"
            if r2_manager.upload_file(file_path, object_name):
                # Get a pre-signed URL for the uploaded file
                download_url = r2_manager.get_presigned_url(object_name)
                uploaded_files.append({
                    "object_name": object_name,
                    "download_url": download_url,
                    "status": "uploaded"
                })
            else:
                uploaded_files.append({
                    "object_name": object_name,
                    "download_url": None,
                    "status": "failed_upload"
                })
    else:
        # Simulated Storage when R2 is not configured
        for file_path in product_files:
            object_name = f"products/{brief_id}/{os.path.basename(file_path)}"
            uploaded_files.append({
                "object_name": object_name,
                "download_url": f"http://simulated.download/products/{brief_id}/{os.path.basename(file_path)}",
                "status": "simulated_upload"
            })

    # --- Step 3: Cleanup (Simulated) ---
    # os.system(f"rm -rf {temp_dir}") # Clean up local temp files

    return jsonify({
        "status": "production_complete",
        "brief_id": brief_id,
        "product_count": len(uploaded_files),
        "uploaded_files_sample": uploaded_files[:5] # Return a sample of 5 files
    })
