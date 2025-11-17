import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Urban Green Spaces",
    page_icon="🌳",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
    <style>
    /* Main styling */
    .main {
        padding: 0rem 1rem;
    }
    
    /* Hero section */
    .hero {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 4rem 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        
    }
    
    .hero h1 {
        font-size: 3rem;
        margin-bottom: 2rem;
        font-weight: 700;
    }
    
    .hero p {
        font-size: 1.3rem;
        opacity: 0.95;
    }
    
    /* Card styling */
    .card {
        background: white;
        padding: 2rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin-bottom: 1.5rem;
        transition: transform 0.3s ease;
    }
    
    .card:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 12px rgba(0,0,0,0.15);
    }
    
    .card h3 {
        color: #667eea;
        margin-bottom: 1rem;
    }
    
    /* Service cards */
    .service-icon {
        font-size: 3rem;
        margin-bottom: 2rem;
    }
    
    /* Review card */
    .review-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
    }
    
    .stars {
        color: #ffc107;
        font-size: 1.2rem;
    }
    
    /* Contact form */
    .contact-info {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 1rem;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #f8f9fa;
    }
    
    /* Stats */
    .stat-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    
    .stat-number {
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 0.5rem;
    }
    
    /* Feature list */
    .feature-item {
        display: flex;
        align-items: center;
        margin-bottom: 1rem;
        padding: 1rem;
        background: #f8f9fa;
        border-radius: 8px;
    }
    
    .feature-icon {
        font-size: 2rem;
        margin-right: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("🌳 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "About", "Services", "Why Us", "Reviews", "Contact"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("""
### Quick Contact
📧 info@urbangreenspace.com  
📞 +1 (555) 123-4567  
📍 123 Green St, City
""")

# HOME PAGE
if page == "Home":
    st.markdown("""
        <div class="hero">
            <h1>🌳 Urban Green Spaces</h1>
            <p>Transforming Cities into Sustainable Green Havens</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="stat-box">
                <div class="stat-number">500+</div>
                <div>Projects Completed</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="stat-box">
                <div class="stat-number">50+</div>
                <div>Cities Served</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="stat-box">
                <div class="stat-number">1M+</div>
                <div>Trees Planted</div>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class="card">
                <h3>🌿 Our Mission</h3>
                <p>We are dedicated to creating sustainable urban green spaces that enhance community well-being, 
                improve air quality, and promote biodiversity in metropolitan areas.</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="card">
                <h3>🌍 Our Vision</h3>
                <p>To transform every urban landscape into a thriving ecosystem where nature and city life 
                coexist harmoniously, creating healthier and happier communities.</p>
            </div>
        """, unsafe_allow_html=True)
    
    
# ABOUT PAGE
elif page == "About":
    st.title("🌳 About Urban Green Spaces")
    
    st.markdown("""
        <div class="hero" style="padding: 3rem 2rem;">
            <h1>Creating Greener Cities for Better Lives</h1>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class="card">
                <h3>Our Story</h3>
                <p>Founded in 2015, Urban Green Spaces emerged from a simple yet powerful idea: every city 
                deserves accessible, beautiful green spaces that serve as lungs for urban environments and 
                sanctuaries for city dwellers.</p>
                
                <p>What started as a small community initiative has grown into a leading force in urban 
                sustainability, working with municipalities, corporations, and communities to design and 
                maintain green spaces that make a real difference.</p>
                
                <p>Our team of landscape architects, environmental scientists, and community planners work 
                collaboratively to create spaces that are not just green, but also functional, inclusive, 
                and sustainable.</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="card">
                <h3>Our Values</h3>
                <div class="feature-item">
                    <div class="feature-icon">🌱</div>
                    <div>
                        <strong>Sustainability:</strong> We prioritize eco-friendly practices and native species
                    </div>
                </div>
                <div class="feature-item">
                    <div class="feature-icon">🤝</div>
                    <div>
                        <strong>Community:</strong> We engage local communities in every project
                    </div>
                </div>
                <div class="feature-item">
                    <div class="feature-icon">🎨</div>
                    <div>
                        <strong>Innovation:</strong> We use cutting-edge design and technology
                    </div>
                </div>
                <div class="feature-item">
                    <div class="feature-icon">♻️</div>
                    <div>
                        <strong>Impact:</strong> We measure and maximize environmental benefits
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="card">
                <h3>📊 Our Impact</h3>
                <ul>
                    <li><strong>500+</strong> Green spaces created</li>
                    <li><strong>1,000,000+</strong> Trees planted</li>
                    <li><strong>50+</strong> Cities transformed</li>
                    <li><strong>85%</strong> Biodiversity increase</li>
                    <li><strong>30%</strong> Air quality improvement</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="card">
                <h3>🏆 Recognition</h3>
                <p>✅ Green City Award 2023</p>
                <p>✅ Sustainability Excellence 2022</p>
                <p>✅ Urban Innovation Prize 2021</p>
                <p>✅ Community Impact Award 2020</p>
            </div>
        """, unsafe_allow_html=True)

# SERVICES PAGE
elif page == "Services":
    st.title("🛠️ Our Services")
    
    st.markdown("""
        <div class="hero" style="padding: 2rem;">
            <h2>Comprehensive Urban Greening Solutions</h2>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="card">
                <div class="service-icon">🏞️</div>
                <h3>Park Design & Development</h3>
                <p>Custom park designs that blend aesthetics with functionality, creating spaces for 
                recreation, relaxation, and community gathering.</p>
                <ul>
                    <li>Master planning</li>
                    <li>Landscape architecture</li>
                    <li>Playground design</li>
                    <li>Walking trails</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="card">
                <div class="service-icon">🌳</div>
                <h3>Urban Forestry</h3>
                <p>Strategic tree planting and management programs to maximize environmental benefits 
                and create urban canopy coverage.</p>
                <ul>
                    <li>Tree planting initiatives</li>
                    <li>Species selection</li>
                    <li>Maintenance programs</li>
                    <li>Health monitoring</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="card">
                <div class="service-icon">🏢</div>
                <h3>Green Roofs & Walls</h3>
                <p>Transform unused vertical and horizontal spaces into thriving green areas that 
                reduce heat islands and improve air quality.</p>
                <ul>
                    <li>Rooftop gardens</li>
                    <li>Living walls</li>
                    <li>Vertical gardens</li>
                    <li>Installation & care</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
            <div class="card">
                <div class="service-icon">🌺</div>
                <h3>Community Gardens</h3>
                <p>Establish and manage community gardens that promote local food production, 
                education, and social connection.</p>
                <ul>
                    <li>Garden setup</li>
                    <li>Plot allocation</li>
                    <li>Training workshops</li>
                    <li>Tool provision</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="card">
                <div class="service-icon">💧</div>
                <h3>Sustainable Water Management</h3>
                <p>Implement eco-friendly irrigation and water conservation systems for efficient 
                resource use.</p>
                <ul>
                    <li>Rain gardens</li>
                    <li>Drip irrigation</li>
                    <li>Water harvesting</li>
                    <li>Native plantings</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
            <div class="card">
                <div class="service-icon">📚</div>
                <h3>Consultation & Planning</h3>
                <p>Expert guidance on urban greening strategies, environmental assessments, and 
                sustainability planning.</p>
                <ul>
                    <li>Site assessments</li>
                    <li>Feasibility studies</li>
                    <li>Sustainability audits</li>
                    <li>Policy development</li>
                </ul>
            </div>
        """, unsafe_allow_html=True)

# WHY US PAGE
elif page == "Why Us":
    st.title("⭐ Why Choose Us")
    
    st.markdown("""
        <div class="hero" style="padding: 2rem;">
            <h2>Your Trusted Partner in Urban Greening</h2>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class="card">
                <h3>🎯 Expertise & Experience</h3>
                <p>With over 8 years in the industry, our team brings unmatched expertise in urban 
                landscape design, environmental science, and sustainable practices. We've successfully 
                completed 500+ projects across 50+ cities.</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="card">
                <h3>🌍 Sustainable Approach</h3>
                <p>We prioritize native species, water conservation, and eco-friendly materials. Our 
                projects reduce carbon footprints, increase biodiversity, and create lasting 
                environmental benefits.</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="card">
                <h3>🤝 Community-Centered</h3>
                <p>We believe green spaces should serve everyone. We engage communities throughout the 
                process, ensuring designs meet local needs and foster pride of ownership.</p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="card">
                <h3>💡 Innovative Solutions</h3>
                <p>We leverage the latest technology and design trends, from smart irrigation systems 
                to biodiversity monitoring, ensuring your green space is both beautiful and efficient.</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="card">
                <h3>📊 Measurable Impact</h3>
                <p>We don't just create pretty spaces—we deliver results. Our projects have demonstrated 
                30% air quality improvements, 40% heat reduction, and 85% increases in urban biodiversity.</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="card">
                <h3>🔧 Full-Service Support</h3>
                <p>From initial consultation to long-term maintenance, we provide comprehensive support. 
                Our relationship doesn't end at installation—we're with you for the long haul.</p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class="card" style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white;">
            <h3 style="color: white;">🏆 What Sets Us Apart</h3>
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; margin-top: 1rem;">
                <div>
                    <h4>✓ Certified Professionals</h4>
                    <p>Landscape architects, ecologists, and sustainability experts</p>
                </div>
                <div>
                    <h4>✓ Award-Winning Designs</h4>
                    <p>Recognized nationally for innovation and impact</p>
                </div>
                <div>
                    <h4>✓ Transparent Pricing</h4>
                    <p>Clear quotes with no hidden costs</p>
                </div>
                <div>
                    <h4>✓ Satisfaction Guarantee</h4>
                    <p>We stand behind our work with comprehensive warranties</p>
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

# REVIEWS PAGE
elif page == "Reviews":
    st.title("⭐ Client Reviews")
    
    st.markdown("""
        <div class="hero" style="padding: 2rem;">
            <h2>What Our Clients Say</h2>
            <p>Don't just take our word for it—hear from those we've worked with</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
            <div class="review-card">
                <div class="stars">⭐⭐⭐⭐⭐</div>
                <h4>Transformed Our Community</h4>
                <p>"Urban Green Spaces turned an abandoned lot into a beautiful community park. 
                The design is stunning, and the team was professional throughout. Our neighborhood 
                has never been more vibrant!"</p>
                <p><strong>- Sarah Mitchell</strong><br>
                <em>Community Board President, Portland</em></p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="review-card">
                <div class="stars">⭐⭐⭐⭐⭐</div>
                <h4>Exceptional Green Roof Installation</h4>
                <p>"We hired them for our corporate building's green roof project. The results 
                exceeded expectations—our energy costs dropped 25%, and employee satisfaction 
                increased significantly. Highly recommend!"</p>
                <p><strong>- James Rodriguez</strong><br>
                <em>Facilities Manager, Tech Corp</em></p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="review-card">
                <div class="stars">⭐⭐⭐⭐⭐</div>
                <h4>Professional and Creative</h4>
                <p>"From concept to completion, the team was fantastic. They listened to our vision 
                and created a park that perfectly balances natural beauty with practical amenities. 
                The maintenance program keeps everything looking perfect."</p>
                <p><strong>- Emily Chen</strong><br>
                <em>City Planner, San Francisco</em></p>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div class="review-card">
                <div class="stars">⭐⭐⭐⭐⭐</div>
                <h4>Outstanding Urban Forestry Work</h4>
                <p>"The urban forestry program they implemented has dramatically improved our city's 
                tree canopy. Their expertise in species selection and placement is evident everywhere. 
                Our air quality metrics have improved significantly."</p>
                <p><strong>- Michael Thompson</strong><br>
                <em>Environmental Director, Seattle</em></p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="review-card">
                <div class="stars">⭐⭐⭐⭐⭐</div>
                <h4>Community Garden Success</h4>
                <p>"They helped us establish a thriving community garden that serves over 100 families. 
                The workshops they provided were invaluable, and the garden design maximizes our 
                limited space brilliantly."</p>
                <p><strong>- Linda Martinez</strong><br>
                <em>Garden Coordinator, Denver</em></p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="review-card">
                <div class="stars">⭐⭐⭐⭐⭐</div>
                <h4>Sustainable and Beautiful</h4>
                <p>"Their commitment to sustainability is genuine. They used native plants, 
                implemented water-saving systems, and created habitats for local wildlife. 
                The result is both eco-friendly and absolutely gorgeous."</p>
                <p><strong>- David Park</strong><br>
                <em>Sustainability Officer, Austin</em></p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class="card" style="background: #f8f9fa; text-align: center;">
            <h3>Overall Rating</h3>
            <div style="font-size: 3rem; color: #ffc107;">⭐⭐⭐⭐⭐</div>
            <h2 style="color: #667eea;">4.9 / 5.0</h2>
            <p style="font-size: 1.2rem;">Based on 250+ client reviews</p>
        </div>
    """, unsafe_allow_html=True)

# CONTACT PAGE
else:
    st.title("📞 Contact Us")
    
    st.markdown("""
        <div class="hero" style="padding: 2rem;">
            <h2>Let's Create Something Green Together</h2>
            <p>Get in touch to discuss your urban greening project</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
            <div class="card">
                <h3>📝 Send Us a Message</h3>
            </div>
        """, unsafe_allow_html=True)
        
        with st.form("contact_form"):
            name = st.text_input("Your Name *")
            email = st.text_input("Email Address *")
            phone = st.text_input("Phone Number")
            
            project_type = st.selectbox(
                "Project Type *",
                ["Park Development", "Urban Forestry", "Green Roof/Wall", 
                 "Community Garden", "Consultation", "Other"]
            )
            
            message = st.text_area("Project Details *", height=150)
            
            submit = st.form_submit_button("Send Message", use_container_width=True)
            
            if submit:
                if name and email and message:
                    st.success("✅ Thank you! We'll get back to you within 24 hours.")
                else:
                    st.error("⚠️ Please fill in all required fields (*)")
    
    with col2:
        st.markdown("""
            <div class="contact-info">
                <h3 style="color: white;">📍 Contact Information</h3>
                <p><strong>Address:</strong><br>
                123 Green Street<br>
                Suite 456<br>
                Eco City, EC 12345</p>
                
                <p><strong>Phone:</strong><br>
                +1 (555) 123-4567</p>
                
                <p><strong>Email:</strong><br>
                info@urbangreenspace.com</p>
                
                <p><strong>Hours:</strong><br>
                Monday - Friday: 9AM - 6PM<br>
                Saturday: 10AM - 4PM<br>
                Sunday: Closed</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
            <div class="card">
                <h4>🌐 Follow Us</h4>
                <p>Stay connected on social media for updates, tips, and inspiration!</p>
                <p>
                📘 Facebook<br>
                📸 Instagram<br>
                🐦 Twitter<br>
                💼 LinkedIn
                </p>
            </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown("""
        <div class="card" style="background: #f8f9fa;">
            <h3>🗺️ Our Service Areas</h3>
            <p>We proudly serve major metropolitan areas across the country, including:</p>
            <p><strong>West Coast:</strong> Seattle, Portland, San Francisco, Los Angeles, San Diego</p>
            <p><strong>East Coast:</strong> Boston, New York, Philadelphia, Washington DC, Miami</p>
            <p><strong>Central:</strong> Chicago, Detroit, Minneapolis, Denver, Austin, Dallas</p>
            <p><em>Don't see your city? Contact us—we're always expanding!</em></p>
        </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem 0;">
        <p>© 2024 Urban Green Spaces. All rights reserved.</p>
        <p>Creating sustainable urban environments, one green space at a time. 🌳</p>
    </div>
""", unsafe_allow_html=True)