from pathlib import Path
import streamlit as st
from PIL import Image

# --- PATH SETTINGS ---
current_dir = Path(__file__).parent if "__file__" in locals() else Path.cwd()
css_file = current_dir / "styles" / "main.css"
resume_file = current_dir / "assets" / "CV.pdf"
profile_pic_path = current_dir / "assets" / "profile-pic.png"

# --- GENERAL SETTINGS ---
PAGE_TITLE = "Digital CV | Mateusz Drozd"
PAGE_ICON = ":wave:"
NAME = "Mateusz Drozd"
DESCRIPTION = (
    "I'm a Computing Technologies student at Ulster University with a passion for "
    "software development and cybersecurity. Skilled in Python, C#, and SQL, I'm eager "
    "to apply my knowledge in real-world projects and grow through hands-on experience."
)
EMAIL = "Matty.drozd@gmail.com"
SOCIAL_MEDIA = { 
    "LinkedIn": "https://www.linkedin.com/in/mateusz-drozd-03583829a/"
}
PROJECTS = {
    "🏆 Business Workflow Automation": "I developed a Python-based automation solution to streamline business processes, complete with documentation and testing.",
    "🏆 Software Solution Development": "I designed and built a custom software application, focusing on efficient algorithms, clear documentation, and technical presentation."
}

# --- PAGE CONFIG ---
st.set_page_config(page_title=PAGE_TITLE, page_icon=PAGE_ICON)


# --- LOAD CSS, PDF & PROFILE PIC ---
with open(css_file) as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

with open(resume_file, "rb") as pdf_file:
    PDFbyte = pdf_file.read()

profile_pic = Image.open(profile_pic_path)

# --- HERO SECTION ---
col1, col2 = st.columns(2, gap="small")
with col1:
    st.image(profile_pic, width=230)

with col2:
    st.title(NAME)
    st.write(DESCRIPTION)
    st.download_button(
        label="📄 Download Resume",
        data=PDFbyte,
        file_name=resume_file.name,
        mime="application/octet-stream",
    )
    st.write("📧", EMAIL)
    

# --- SOCIAL LINKS ---
    for platform, link in SOCIAL_MEDIA.items():
        st.markdown(f"🔗 [{platform}]({link})", unsafe_allow_html=True)




# --- Experience & Qulifications --- 
st.write("#")
st.subheader("Expereince & Qulifications")
st.write(
    """
- ✅ Currently pursuing a BSc in Computing Technologies at Ulster University, with key modules in software development, cybersecurity, and cloud computing
- ✅ Gained practical experience through coursework projects focused on workflow automation and software solution development using Python and modern frameworks
- ✅ Proficient in Python, C#, SQL, and web technologies, with additional experience in tools like Docker and Wireshark, and a proven ability to collaborate and lead in team environments
- ✅ Developed strong problem sovling and operational skills as a Supervisor at Swifts Spar managing teams, handling inventory and finances
"""
) 

# --- SKILLS ---
st.write("#")
st.subheader("Hard Skills")
st.write(
    """
- 🧑‍💻 Programming: Python, C#, SQL
- 🗄️ Databases: MySQL
- 🛠️ Tools & Platforms: Visual Studio Code, Wireshark, Docker
- ⚙️ Frameworks: Robot Framework, Laravel
""" 
)

# --- WORK History --- 
st.write("#")
st.subheader("Work History")
st.write("---")

# --- JOB 1 
st.write ("Team Supervisor  | Swift's Spar")
st.write("09/2020 - 08/2022")
st.write(
    """
-  I led a team to ensure smooth daily operations, excellent customer service, and a well-organized store environment
-  I played a key role in training and motivating team members to meet sales targets and enhance customer satisfaction
-  This experience strengthened my leadership, problem-solving, and multitasking abilities, allowing me to develop a strong foundation in retail management
"""
)

# --- JOB 2 
st.write("#")
st.write ("Sales Advisor | RiverIsland")
st.write("09/2023 - Present")
st.write(
    """
-  As a Sales Assistant & Stockroom Operations Associate at River Island, I provided excellent customer service, assisting shoppers with styling advice and product recommendations
-  I managed inventory, organized deliveries, replenished stock efficiently and ensured accurate stock rotation
-  This experience strengthened my leadership, problem-solving, and multitasking abilities, allowing me to develop a strong foundation in retail management
"""
)

# --- JOB 3 
st.write("#")
st.write ("Sales & Stockroom Associate | Footlocker")
st.write("02/2025 - Present")
st.write(
    """
-  I provide exceptional customer service by helping shoppers find the perfect footwear, apparel, and accessories
-  I engage with customers, offer expert advice, and ensure they have a positive shopping experience while maintaining strong product knowledge
-  With a passion for sneakers and sportswear, I thrive in a fast-paced, team-oriented environment and am always focused on driving sales and delivering great service
"""
)

