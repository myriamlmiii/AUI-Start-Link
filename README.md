# AUI Start Link

**[Try mentor matching](https://myriamlmiii.github.io/myriamlmiii/#incubator)** · [Run the app](#run-the-directory) · [Tests](test_directory.py)

## Run the directory

The default mode uses three fictional student projects. No credentials or database are needed.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest -v
python -m streamlit run app.py
```

### Connected deployments

Set `AUI_MODE=connected`, `SUPABASE_URL` and `SUPABASE_PUBLISHABLE_KEY` in the host environment. Use a hosted Supabase project with email authentication, confirmed email addresses and an approved access policy. The directory expects a `projects` table with `Name`, `Field`, `Status` and numeric `Funding` fields. It reads at most 200 rows. Enable row-level security and review access for both anonymous and authenticated users before connecting it. Interest metadata does not grant permissions.

The optional `db.py` connection check runs separately and requires psycopg2 and a local `DATABASE_URL`. Keep database credentials out of the web app. The local tests cover filtering, denied sessions and the query projection. Real account provisioning requires a separate staging test.

## Founder's Story

I founded AUI Start Link as a visionary mini-incubator initiative to transform innovation at Al Akhawayn University. Recognizing the incredible potential within our student community and the need for structured support systems, I developed this platform to bridge the critical gap between student innovators and strategic opportunities.

This project represents my commitment to enhancing our university's entrepreneurial ecosystem by creating meaningful connections that empower students to transform their ideas into impactful realities.

## 🎯 Mission & Vision

**Mission**: To democratize access to innovation resources and create a thriving environment where every AUI student with a visionary idea can find the support, mentorship, and funding they need to succeed.

**Vision**: Establish AUI as a leading hub of student innovation in Morocco and beyond by systematically matching our brightest minds with the resources that amplify their impact.

## 🌟 The Problem We Solve

At AUI, we observed three critical challenges:
1. **Visibility Gap**: Exceptional student projects remained undiscovered
2. **Connection Barrier**: No systematic way for investors to find promising ventures
3. **Resource Scattering**: Support systems operated in isolation without coordination

AUI Start Link provides the unified platform that addresses all these challenges simultaneously.

## 🚀 Platform Impact

### For Students
- **Showcase Innovation**: Present projects to a curated audience of potential supporters
- **Access Resources**: Connect with mentors, investors, and collaborators
- **Accelerate Growth**: Transform academic projects into real-world solutions

### For Investors & Partners
- **Discover Talent**: Access vetted, high-potential student ventures
- **Strategic Engagement**: Filter and connect with projects matching investment criteria
- **Ecosystem Building**: Contribute to developing Morocco's next generation of innovators

### For AUI University
- **Enhanced Reputation**: Showcase student innovation and institutional support
- **Alumni Engagement**: Create meaningful ways for successful graduates to give back
- **Innovation Pipeline**: Systematically nurture and scale student entrepreneurship

## 📊 Our Approach

### Domain Specialization
We focus on four key impact areas:
- **Technology**: Software, AI, and digital solutions
- **Health**: Medical innovations and healthcare technology
- **Education**: Learning platforms and educational tools
- **Environment**: Sustainable solutions and green technology

### Intelligent Matching
Our platform uses sophisticated filtering to ensure:
- Investors find projects aligned with their expertise and interests
- Students connect with the most relevant support networks
- All connections create mutual value and growth opportunities

## 🛠 Technical Excellence

Built with cutting-edge technology:
- **Streamlit**: Interactive, user-friendly interface
- **Supabase**: Secure, real-time database management
- **Python**: Robust backend architecture
- **Git**: Professional version control and collaboration

## 🎓 University Presentation

This platform was formally presented to Al Akhawayn University leadership as a strategic initiative to:
- Enhance the university's innovation infrastructure
- Create measurable outcomes for student projects
- Position AUI at the forefront of educational innovation in Morocco
- Build sustainable bridges between academia and industry

## 📈 Future Vision

As the founder, I envision AUI Start Link evolving into:
- A central hub for North African student innovation
- A model for other universities in the region
- A pipeline that consistently produces successful student-led ventures
- A community where innovation becomes part of our institutional DNA

## 👤 Founder

**Meriem Lmoubariki**
- Founder & Lead Developer, AUI Start Link
- Visionary behind AUI's mini-incubator initiative
- Passionate about empowering student innovation
- Email: m.lmoubariki@aui.ma

---

*"I believe every student at AUI has the potential to change the world. AUI Start Link is my commitment to ensuring they have the platform to do so."* - Meriem Lmoubariki

*Transforming student ideas into impactful innovations at Al Akhawayn University*
