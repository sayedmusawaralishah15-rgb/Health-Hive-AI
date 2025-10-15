import streamlit as st
from PIL import Image
import tensorflow as tf
import numpy as np

# Load the pre-trained model
model = tf.keras.models.load_model('malnutrition_model.h5')
class_names = ['malnourished', 'normal']

treatment_recommendations = {
    'malnourished': [
        'Provide Adequate Protein: Protein is essential for tissue repair and growth. Include protein-rich foods such as lean meats, fish, eggs, dairy products, legumes, and nuts in the childs diet.',
        'Offer Nutrient-Dense Foods: Focus on nutrient-dense foods that provide essential vitamins and minerals. Include a variety of fruits, vegetables, whole grains, and healthy fats in the diet.',
        'Address Micronutrient Deficiencies: Identify and address any micronutrient deficiencies by including foods rich in vitamins and minerals. Consider supplementation if necessary, under the guidance of a healthcare professional.',
        'Promote Hydration: Encourage adequate fluid intake, preferably water or other healthy beverages, to prevent dehydration and support overall health.',
        'Frequent, Small Meals: Offer frequent small meals and snacks throughout the day to provide a steady source of energy and nutrients.',
        'Monitor Growth and Progress: Regularly monitor the childs growth and nutritional status to track progress and make adjustments to the treatment plan as needed.',
        'Ensure Adequate Rest and Care: Ensure the child gets sufficient rest and care to support recovery. Adequate sleep and a supportive environment are crucial for overall well-being.',
        'Promote Breastfeeding (for infants): If the child is an infant and breastfeeding is possible, encourage exclusive breastfeeding for the first six months of life, followed by continued breastfeeding along with complementary foods.',
        'Education and Support for Caregivers: Provide education and support to caregivers on proper nutrition, food preparation, hygiene practices, and other relevant aspects of caring for a malnourished child.',
        'Follow-up Care: Schedule regular follow-up appointments with healthcare professionals to monitor the childs progress and adjust the treatment plan as necessary.',
        'Address Underlying Causes: Identify and address any underlying factors contributing to malnutrition, such as inadequate access to food, poverty, or health issues, to prevent recurrence.'
    ],
    'normal': [
        'Maintain a balanced diet with variety of nutritious foods',
        'Regular health check-ups to monitor development',
        'Continue education on nutrition and hygiene practices'
    ]
}

def classify_malnutrition(image):
    # Preprocess the image
    image = np.asarray(image.resize((256, 256)))
    image = np.expand_dims(image, axis=0)

    # Make predictions
    predictions = model.predict(image)[0]
    predicted_class_index = np.argmax(predictions)
    predicted_class = class_names[predicted_class_index]
    predicted_probability = predictions[predicted_class_index]

    return predicted_class, predictions

# Custom CSS styling for professional appearance
st.markdown("""
    <style>
        .main {
            background-color: #f8f9fa;
        }
        
        .title, .content {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            color: #2c3e50;
        }
        
        .main-header {
            background: linear-gradient(135deg, #1a936f 0%, #88d498 100%);
            padding: 2rem;
            border-radius: 0 0 20px 20px;
            margin-bottom: 2rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            color: white;
            text-align: center;
        }
        
        .main-header h1 {
            font-size: 2.5rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }
        
        .main-header p {
            font-size: 1.2rem;
            opacity: 0.9;
        }
        
        .card {
            background-color: white;
            border-radius: 15px;
            padding: 1.5rem;
            box-shadow: 0 4px 6px rgba(0, 0, 0, 0.05);
            margin-bottom: 1.5rem;
            border-left: 5px solid #1a936f;
        }
        
        .card-title {
            color: #1a936f;
            font-weight: 600;
            margin-bottom: 1rem;
            font-size: 1.4rem;
        }
        
        .result-normal {
            background-color: #d4edda;
            border-left: 5px solid #28a745;
            padding: 1rem;
            border-radius: 10px;
            margin: 1rem 0;
        }
        
        .result-malnourished {
            background-color: #f8d7da;
            border-left: 5px solid #dc3545;
            padding: 1rem;
            border-radius: 10px;
            margin: 1rem 0;
        }
        
        .result-title {
            font-weight: 700;
            font-size: 1.3rem;
            margin-bottom: 0.5rem;
        }
        
        .recommendation, .doctor-info {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            font-size: 1rem;
            color: #2c3e50;
            margin-bottom: 15px;
            line-height: 1.6;
        }
        
        .recommendation-item {
            background-color: #f8f9fa;
            padding: 1rem;
            border-radius: 8px;
            margin-bottom: 0.8rem;
            border-left: 3px solid #1a936f;
        }
        
        .doctor-card {
            background-color: #e8f4f1;
            padding: 1rem;
            border-radius: 10px;
            margin-bottom: 1rem;
            box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
        }
        
        .stButton button {
            background: linear-gradient(135deg, #1a936f 0%, #88d498 100%);
            color: white;
            font-weight: 600;
            border: none;
            border-radius: 8px;
            padding: 0.7rem 1.5rem;
            font-size: 1rem;
            transition: all 0.3s ease;
            width: 100%;
        }
        
        .stButton button:hover {
            transform: translateY(-2px);
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }
        
        .image-container {
            display: flex;
            justify-content: center;
            margin: 1.5rem 0;
        }
        
        .uploaded-image {
            max-width: 100%;
            border-radius: 15px;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }
        
        .logo-container {
            display: flex;
            justify-content: center;
            margin-bottom: 1rem;
        }
        
        .logo-image {
            max-width: 120px;
            border-radius: 50%;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
        }
        
        .footer {
            text-align: center;
            margin-top: 3rem;
            padding: 1.5rem;
            background-color: #2c3e50;
            color: white;
            border-radius: 15px 15px 0 0;
        }
        
        .probability-bar {
            height: 10px;
            background-color: #e9ecef;
            border-radius: 5px;
            margin: 0.5rem 0;
            overflow: hidden;
        }
        
        .probability-fill {
            height: 100%;
            border-radius: 5px;
        }
        
        .malnourished-fill {
            background: linear-gradient(90deg, #dc3545, #e35d6a);
        }
        
        .normal-fill {
            background: linear-gradient(90deg, #28a745, #5cb85c);
        }
        
        .upload-section {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 15px;
            color: white;
            text-align: center;
            margin-bottom: 2rem;
        }
    </style>
""", unsafe_allow_html=True)

# Header section
st.markdown("""
    <div class="main-header">
        <h1>Healthy Hive AI</h1>
        <p>Advanced Child Nutrition Assessment System</p>
    </div>
""", unsafe_allow_html=True)

# Display logo if available
try:
    logo_image = Image.open('logo.png')
    st.markdown('<div class="logo-container">', unsafe_allow_html=True)
    st.image(logo_image, width=120)
    st.markdown('</div>', unsafe_allow_html=True)
except:
    pass

# Main content
st.markdown("""
    <div class="card">
        <div class="card-title">About NutriVision</div>
        <p>Healthy Hive uses advanced artificial intelligence to analyze images of children and detect potential signs of malnutrition. 
        Our system provides immediate assessment and personalized recommendations to support child health and nutrition.</p>
    </div>
""", unsafe_allow_html=True)

# Upload section
st.markdown("""
    <div class="upload-section">
        <h3>Upload Child's Image for Analysis</h3>
        <p>Please upload a clear, front-facing image of the child. Ensure good lighting and visibility for accurate assessment.</p>
    </div>
""", unsafe_allow_html=True)

# Upload image
uploaded_image = st.file_uploader("Choose an image file", type=["jpg", "jpeg", "png"], label_visibility="collapsed")

if uploaded_image is not None:
    # Display the uploaded image
    image = Image.open(uploaded_image)
    st.markdown('<div class="image-container">', unsafe_allow_html=True)
    st.image(image, caption='Uploaded Image', use_column_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    # Classify malnutrition
    predicted_class, probabilities = classify_malnutrition(image)
    
    # Display results
    if predicted_class == 'malnourished':
        st.markdown(f"""
            <div class="result-malnourished">
                <div class="result-title">Assessment Result: Potential Malnutrition Detected</div>
                <p>Our analysis indicates signs that may suggest malnutrition. Please consult with healthcare professionals for proper diagnosis and treatment.</p>
            </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown(f"""
            <div class="result-normal">
                <div class="result-title">Assessment Result: Normal Nutritional Status</div>
                <p>Our analysis indicates normal nutritional status. Continue with current healthy practices and regular monitoring.</p>
            </div>
        """, unsafe_allow_html=True)
    
    # Probability visualization
    st.markdown("""
        <div class="card">
            <div class="card-title">Analysis Confidence</div>
    """, unsafe_allow_html=True)
    
    malnourished_prob = probabilities[0]
    normal_prob = probabilities[1]
    
    st.markdown(f"""
        <p><b>Malnourished Probability:</b> {malnourished_prob:.2%}</p>
        <div class="probability-bar">
            <div class="probability-fill malnourished-fill" style="width: {malnourished_prob*100}%"></div>
        </div>
        
        <p><b>Normal Probability:</b> {normal_prob:.2%}</p>
        <div class="probability-bar">
            <div class="probability-fill normal-fill" style="width: {normal_prob*100}%"></div>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Display treatment recommendations
    if predicted_class == 'malnourished':
        st.markdown("""
            <div class="card">
                <div class="card-title">Recommended Nutritional Interventions</div>
                <p>Based on the assessment, here are evidence-based recommendations to address potential malnutrition:</p>
            </div>
        """, unsafe_allow_html=True)
        
        recommendations = treatment_recommendations['malnourished']
        for i, recommendation in enumerate(recommendations):
            st.markdown(f'<div class="recommendation-item"><b>Recommendation {i+1}:</b> {recommendation}</div>', unsafe_allow_html=True)

        # Display doctors information
        st.markdown("""
            <div class="card">
                <div class="card-title">Recommended Healthcare Providers</div>
                <p>Consult with these qualified healthcare professionals for proper diagnosis and treatment:</p>
            </div>
        """, unsafe_allow_html=True)
        
        doctors_info = [
            {"name": "Dr. Mehbob Alam", "contact": "0331 2311809", "location": "Karachi", "specialty": "Pediatric Nutrition"},
            {"name": "Dr. Mubina Agboatwalla", "contact": "0346 1969233", "location": "Karachi", "specialty": "Child Health Specialist"},
            {"name": "Dr. Muhammad Hussain", "contact": "02138140600", "location": "Quetta, Balochistan", "specialty": "Pediatrician"},
            {"name": "Dr. Malik Tariq Hussain", "contact": "04238375255", "location": "Quetta, Balochistan", "specialty": "Nutrition Specialist"},
            {"name": "Dr. Muhammad Ramzan", "contact": "04238375255", "location": "Quetta, Balochistan", "specialty": "Child Development"}
        ]
        
        for doctor in doctors_info:
            st.markdown(f"""
                <div class="doctor-card">
                    <h4>{doctor['name']}</h4>
                    <p><b>Specialty:</b> {doctor['specialty']}</p>
                    <p><b>Contact:</b> {doctor['contact']}</p>
                    <p><b>Location:</b> {doctor['location']}</p>
                </div>
            """, unsafe_allow_html=True)
    else:
        st.markdown("""
            <div class="card">
                <div class="card-title">Health Maintenance Recommendations</div>
                <p>To maintain optimal health and nutrition:</p>
            </div>
        """, unsafe_allow_html=True)
        
        recommendations = treatment_recommendations['normal']
        for i, recommendation in enumerate(recommendations):
            st.markdown(f'<div class="recommendation-item"><b>Recommendation {i+1}:</b> {recommendation}</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
    <div class="footer">
        <p><b>Healthy Hive AI</b> - Advanced Child Nutrition Assessment System</p>
        <p>Disclaimer: This tool provides preliminary assessment only. Always consult healthcare professionals for medical diagnosis.</p>
        <p>Healthy Hive AI 2025. All rights reserved.</p>
    </div>
""", unsafe_allow_html=True)