import os

scss_dir = "assets/scss"
os.makedirs(f"{scss_dir}/pages", exist_ok=True)
os.makedirs(f"{scss_dir}/components", exist_ok=True)

variables = """@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');

:root {
  --primary: #0ea5e9;
  --accent: #8b5cf6;
  --bg-dark: #020617;
  --bg-card: rgba(255, 255, 255, 0.05);
  --text-white: #ffffff;
  --text-gray: #9ca3af;
  --border-color: rgba(255, 255, 255, 0.1);
  --font-main: 'Outfit', sans-serif;
  --transition: all 0.3s ease;
}
"""

global_styles = """* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

html {
  scroll-behavior: smooth;
}

body {
  font-family: var(--font-main);
  background-color: var(--bg-dark);
  color: var(--text-white);
  overflow-x: hidden;
  line-height: 1.6;
}

a {
  text-decoration: none;
  color: inherit;
}

ul {
  list-style: none;
}

img {
  max-width: 100%;
  display: block;
}

.container {
  max-width: 1024px;
  margin: 0 auto;
  padding: 0 20px;
}

.section {
  padding: 100px 0;
  min-height: 100vh;
  display: flex;
  align-items: center;
}

.section-title {
  font-size: 2.5rem;
  font-weight: 700;
  display: inline-block;
  border-bottom: 4px solid var(--primary);
  margin-bottom: 20px;
}

.section-subtitle {
  color: var(--text-gray);
  margin-bottom: 40px;
  font-size: 1.1rem;
}

.text-gradient {
  background: linear-gradient(to right, var(--primary), var(--accent));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}
"""

buttons = """.btn-primary {
  background: linear-gradient(to right, var(--primary), var(--accent));
  color: var(--text-white);
  padding: 12px 32px;
  border-radius: 50px;
  font-weight: 600;
  transition: var(--transition);
  display: inline-flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 0 20px rgba(14, 165, 233, 0.4);
  border: none;
  cursor: pointer;

  &:hover {
    transform: scale(1.05);
  }
}

.btn-secondary {
  background: var(--bg-card);
  backdrop-filter: blur(10px);
  border: 1px solid var(--border-color);
  color: var(--text-white);
  padding: 12px 32px;
  border-radius: 50px;
  font-weight: 600;
  transition: var(--transition);
  display: inline-flex;
  align-items: center;
  justify-content: center;

  &:hover {
    background: rgba(255, 255, 255, 0.1);
    border-color: rgba(14, 165, 233, 0.5);
  }
}
"""

header = """/* Header */
.header {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 80px;
  background: rgba(2, 6, 23, 0.8);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--border-color);
  z-index: 100;
  display: flex;
  align-items: center;

  .nav-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    width: 100%;
  }

  .logo {
    font-size: 2rem;
    font-weight: 700;
    
    span {
      color: var(--primary);
    }
  }

  .nav-menu {
    display: flex;
    gap: 20px;

    li a {
      color: var(--text-gray);
      font-weight: 500;
      transition: var(--transition);
      padding: 8px 16px;
      
      &:hover, &.active {
        color: var(--text-white);
        transform: scale(1.05);
      }
    }
  }

  .mobile-toggle {
    display: none;
    background: none;
    border: none;
    color: var(--text-gray);
    font-size: 1.5rem;
    cursor: pointer;
  }
}

@media (max-width: 768px) {
  .header {
    .nav-menu {
      display: none;
      position: absolute;
      top: 80px;
      left: 0;
      width: 100%;
      background: var(--bg-dark);
      flex-direction: column;
      align-items: center;
      padding: 20px 0;
      border-bottom: 1px solid var(--border-color);

      &.active {
        display: flex;
      }
    }
    .mobile-toggle {
      display: block;
    }
  }
}
"""

footer = """/* Footer */
.footer {
  text-align: center;
  padding: 50px 20px;
  border-top: 1px solid rgba(14, 165, 233, 0.2);
  position: relative;

  &::before {
    content: '';
    position: absolute;
    top: 0;
    left: 50%;
    transform: translateX(-50%);
    width: 80%;
    height: 1px;
    background: linear-gradient(to right, transparent, var(--primary), transparent);
    opacity: 0.5;
  }

  h2 {
    font-size: 2rem;
    margin-bottom: 10px;
    span { color: var(--primary); }
  }

  p {
    color: var(--text-gray);
    margin-bottom: 30px;
  }

  .copyright {
    padding-top: 30px;
    border-top: 1px solid #1e293b;
    color: var(--text-gray);
    font-size: 0.9rem;
  }
}
"""

hero = """/* Hero Section */
.hero {
  position: relative;
  overflow: hidden;
  
  .glow-1 {
    position: absolute;
    top: -10%;
    left: -10%;
    width: 40%;
    height: 50%;
    background: rgba(14, 165, 233, 0.2);
    filter: blur(120px);
    border-radius: 50%;
    z-index: -1;
  }
  
  .glow-2 {
    position: absolute;
    bottom: -10%;
    right: -10%;
    width: 40%;
    height: 50%;
    background: rgba(139, 92, 246, 0.2);
    filter: blur(120px);
    border-radius: 50%;
    z-index: -1;
  }

  .hero-content {
    display: flex;
    align-items: center;
    gap: 50px;
  }

  .hero-text {
    flex: 1;

    .subtitle {
      color: var(--primary);
      text-transform: uppercase;
      letter-spacing: 2px;
      margin-bottom: 15px;
      display: block;
      font-weight: 500;
    }

    h1 {
      font-size: 4rem;
      line-height: 1.1;
      margin-bottom: 20px;
    }

    p {
      color: var(--text-gray);
      font-size: 1.1rem;
      margin-bottom: 30px;
      max-width: 500px;
    }

    .hero-btns {
      display: flex;
      gap: 15px;
    }
  }

  .hero-image {
    flex: 1;
    display: flex;
    justify-content: flex-end;

    .img-box {
      width: 320px;
      height: 320px;
      border-radius: 50%;
      border: 4px solid var(--primary);
      overflow: hidden;
      animation: pulseGlow 2s infinite ease-in-out;

      img {
        width: 100%;
        height: 100%;
        object-fit: cover;
        object-position: top;
      }
    }
  }
}

@keyframes pulseGlow {
  0%, 100% { box-shadow: 0 0 15px 2px rgba(14, 165, 233, 0.4); }
  50% { box-shadow: 0 0 30px 10px rgba(14, 165, 233, 0.8); }
}

@media (max-width: 768px) {
  .hero .hero-content {
    flex-direction: column-reverse;
    text-align: center;
    margin-top: 50px;
  }
  .hero .hero-text h1 { font-size: 3rem; }
  .hero .hero-text .hero-btns { justify-content: center; }
  .hero .hero-image { justify-content: center; }
}
"""

services = """/* Services */
.services-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.service-card {
  background: var(--bg-card);
  border: 1px solid var(--border-color);
  padding: 40px;
  border-radius: 20px;
  position: relative;
  overflow: hidden;
  transition: var(--transition);

  &:hover {
    box-shadow: 0 0 15px 2px rgba(14, 165, 233, 0.4);
    transform: translateY(-5px);
  }

  .card-glow {
    position: absolute;
    top: -50px;
    right: -50px;
    width: 150px;
    height: 150px;
    background: radial-gradient(circle, rgba(14,165,233,0.1) 0%, rgba(139,92,246,0.1) 100%);
    border-radius: 50%;
    filter: blur(20px);
    transition: var(--transition);
  }

  &:hover .card-glow {
    transform: scale(1.5);
  }

  h3 {
    font-size: 1.5rem;
    margin-bottom: 15px;
    position: relative;
    z-index: 1;
  }

  p {
    color: var(--text-gray);
    position: relative;
    z-index: 1;
  }
}
"""

skills = """/* Skills */
.skills-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 30px;
  text-align: center;
}

.skill-card {
  background: #0f172a;
  border: 1px solid #1e293b;
  padding: 30px 20px;
  border-radius: 15px;
  transition: var(--transition);
  
  &:hover {
    transform: scale(1.05);
  }

  &.wordpress:hover { box-shadow: 0 0 15px rgba(33, 117, 155, 0.5); }
  &.javascript:hover { box-shadow: 0 0 15px rgba(247, 223, 30, 0.5); }
  &.react:hover { box-shadow: 0 0 15px rgba(97, 218, 251, 0.5); }
  &.php:hover { box-shadow: 0 0 15px rgba(119, 123, 179, 0.5); }
  &.html:hover { box-shadow: 0 0 15px rgba(227, 79, 38, 0.5); }
  &.css:hover { box-shadow: 0 0 15px rgba(21, 114, 182, 0.5); }

  .icon {
    width: 60px;
    height: 60px;
    margin: 0 auto 15px;
    background: #1e293b;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 24px;
  }

  h4 {
    font-size: 1.1rem;
    font-weight: 600;
  }
}
"""

projects = """/* Projects */
.projects-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
  gap: 30px;
}

.project-card {
  background: var(--bg-dark);
  border: 1px solid #1e293b;
  border-radius: 15px;
  overflow: hidden;
  transition: var(--transition);
  display: flex;
  flex-direction: column;

  &:hover {
    box-shadow: 0 0 15px rgba(14, 165, 233, 0.4);
    transform: translateY(-5px);
  }

  .project-img {
    height: 200px;
    background: #1e293b;
  }

  .project-info {
    padding: 20px;
    flex: 1;
    display: flex;
    flex-direction: column;

    h3 {
      color: var(--accent);
      margin-bottom: 10px;
    }

    p {
      color: var(--text-gray);
      font-size: 0.9rem;
      margin-bottom: 20px;
      flex: 1;
    }

    .project-btns {
      display: flex;
      gap: 15px;
      
      button {
        flex: 1;
        padding: 8px;
        background: #1e293b;
        color: var(--text-white);
        border: none;
        border-radius: 5px;
        cursor: pointer;
        transition: var(--transition);

        &:hover {
          background: var(--primary);
        }
      }
    }
  }
}
"""

contact = """/* Contact */
.contact-form {
  max-width: 600px;
  margin: 0 auto;
  display: flex;
  flex-direction: column;
  gap: 20px;

  input, textarea {
    width: 100%;
    padding: 15px;
    background: transparent;
    border: 2px solid #1e293b;
    border-radius: 8px;
    color: var(--text-white);
    font-family: inherit;
    outline: none;
    transition: var(--transition);

    &:focus {
      border-color: var(--primary);
    }
  }

  button {
    margin-top: 10px;
    align-self: center;
  }
}
"""

about = """/* About */
/* Specific about page styles can go here */
"""

testimonials = """/* Testimonials */
/* Specific testimonials styles can go here */
"""

# Write files
with open(f"{scss_dir}/_variables.scss", "w") as f: f.write(variables)
with open(f"{scss_dir}/_global.scss", "w") as f: f.write(global_styles)

with open(f"{scss_dir}/components/_buttons.scss", "w") as f: f.write(buttons)
with open(f"{scss_dir}/components/_header.scss", "w") as f: f.write(header)
with open(f"{scss_dir}/components/_footer.scss", "w") as f: f.write(footer)

with open(f"{scss_dir}/pages/_hero.scss", "w") as f: f.write(hero)
with open(f"{scss_dir}/pages/_services.scss", "w") as f: f.write(services)
with open(f"{scss_dir}/pages/_skills.scss", "w") as f: f.write(skills)
with open(f"{scss_dir}/pages/_projects.scss", "w") as f: f.write(projects)
with open(f"{scss_dir}/pages/_contact.scss", "w") as f: f.write(contact)
with open(f"{scss_dir}/pages/_about.scss", "w") as f: f.write(about)
with open(f"{scss_dir}/pages/_testimonials.scss", "w") as f: f.write(testimonials)

main_style = """@import 'variables';
@import 'global';

// Components
@import 'components/buttons';
@import 'components/header';
@import 'components/footer';

// Pages
@import 'pages/hero';
@import 'pages/about';
@import 'pages/services';
@import 'pages/skills';
@import 'pages/projects';
@import 'pages/testimonials';
@import 'pages/contact';
"""

with open(f"{scss_dir}/style.scss", "w") as f: f.write(main_style)
