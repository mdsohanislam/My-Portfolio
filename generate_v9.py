import os

# Version 9: Pure High-Performance CSS Text Roller Layout
header = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MS Sohan Islam Piash | Portfolio</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
    <link rel="stylesheet" href="./assets/css/style.css">
</head>
<body>
    <header class="header">
        <div class="container nav-container">
            <div class="logo" data-aos="fade-down"><a href="index.html">Piash<span>.</span></a></div>
            <ul class="nav-menu" id="nav-menu" data-aos="fade-down" data-aos-delay="100">
                <li><a href="index.html">Home</a></li>
                <li><a href="about.html">About</a></li>
                <li><a href="services.html">Services</a></li>
                <li><a href="skills.html">Skills</a></li>
                <li><a href="projects.html">Projects</a></li>
                <li><a href="blog.html">Blog</a></li>
                <li><a href="testimonials.html">Reviews</a></li>
                <li><a href="contact.html">Contact</a></li>
            </ul>
            <button class="mobile-toggle" id="mobile-toggle" data-aos="fade-down"><i class="fas fa-bars"></i></button>
        </div>
    </header>
"""

footer = """
    <footer class="footer">
        <div class="footer-cta-container">
            <div class="footer-cta" data-aos="zoom-in">
                <div class="cta-text"><h2>Ready to build your next project?</h2><p>Let's collaborate to turn your vision into digital reality.</p></div>
                <div class="cta-btn"><a href="contact.html" class="btn-primary">Get In Touch <i class="fas fa-arrow-right" style="margin-left: 10px;"></i></a></div>
            </div>
        </div>
        <div class="container footer-main">
            <div class="footer-brand" data-aos="fade-right">
                <div class="logo">Piash<span>.</span></div>
                <p>Passionate Full-Stack WordPress Developer crafting high-performance web experiences.</p>
                <div class="social-icons"><a href="#"><i class="fab fa-facebook-f"></i></a><a href="#"><i class="fab fa-twitter"></i></a><a href="#"><i class="fab fa-linkedin-in"></i></a><a href="#"><i class="fab fa-github"></i></a></div>
            </div>
            <div class="footer-links-group" data-aos="fade-up">
                <div class="footer-links"><h4>Explore</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About</a></li><li><a href="projects.html">Portfolio</a></li></ul></div>
                <div class="footer-links"><h4>Services</h4><ul><li><a href="#">Custom WP</a></li><li><a href="#">React Apps</a></li></ul></div>
                <div class="footer-newsletter"><h4>Newsletter</h4><p>Join update stream.</p><form class="newsletter-form"><input type="email" placeholder="Email" required><button type="submit"><i class="fas fa-paper-plane"></i></button></form></div>
            </div>
        </div>
        <div class="footer-bottom"><div class="container flex-bottom"><p>&copy; 2026 MS Sohan Islam Piash.</p></div></div>
    </footer>
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        AOS.init({duration: 800, once: true, offset: 50});
        const btn = document.getElementById('mobile-toggle');
        const menu = document.getElementById('nav-menu');
        btn.addEventListener('click', () => {
            menu.classList.toggle('active');
            const ic = btn.querySelector('i');
            if(menu.classList.contains('active')) { ic.classList.replace('fa-bars', 'fa-times'); } 
            else { ic.classList.replace('fa-times', 'fa-bars'); }
        });
    </script>
</body>
</html>"""

# Updated hero with pure CSS vertical text slider logic
hero_content = """
    <section class="hero section">
        <div class="glow-1"></div><div class="glow-2"></div>
        <div class="container hero-content">
            <div class="hero-text" data-aos="fade-right">
                <span class="subtitle">WELCOME TO MY UNIVERSE</span>
                <h1>
                  I'm a <span class="text-gradient">Full-Stack</span>
                  <div class="hero-text-roller">
                    <div class="roller-track">
                      <span>WordPress</span>
                      <span>Frontend</span>
                      <span>Backend</span>
                      <span>React.js</span>
                      <span>WordPress</span> <!-- Duplicate allows flawless infinite loop visually -->
                    </div>
                  </div>
                  Developer
                </h1>
                <p>Hi, I am MS Sohan Islam Piash. I craft premium, high-performance web experiences. From pixel-perfect frontends to robust backend architectures.</p>
                <div class="hero-btns"><a href="projects.html" class="btn-primary">View Portfolio</a><a href="contact.html" class="btn-secondary">Download Resume</a></div>
            </div>
            <div class="hero-image" data-aos="fade-left"><div class="img-box"><img src="profile.jpg" alt="Piash"></div></div>
        </div>
    </section>
"""

about_content = """
    <section class="section" id="about">
        <div class="container">
            <div class="about-grid">
                <div class="about-content" data-aos="fade-right">
                    <h2 class="section-title">About Me</h2>
                    <p>I specialize in creating custom WordPress themes, developing powerful plugins, and building robust web applications from scratch. Expert systems engineering.</p>
                    <div class="about-stats"><div class="stat-item"><h3>5+</h3><p>Years</p></div><div class="stat-item"><h3>150+</h3><p>Done</p></div><div class="stat-item"><h3>100%</h3><p>Score</p></div></div>
                </div>
                <div class="about-image-container" data-aos="fade-left"><img src="about-img.png" alt="Visual" class="about-img"></div>
            </div>
        </div>
    </section>
"""

services_content = """
    <section class="section" id="services" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align: center;" data-aos="fade-up"><h2 class="section-title">What I Do</h2></div>
            <div class="services-grid">
                <div class="service-card" data-aos="zoom-in"><div class="card-glow"></div><h3>WordPress Solutions</h3><p>Customized premium engines constructed for high velocity scaling.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="100"><div class="card-glow"></div><h3>Frontend Dev</h3><p>Dynamic application programming using React and Next environments.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="200"><div class="card-glow"></div><h3>Backend Infra</h3><p>Secure architecture orchestration and normalized database modeling.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="300"><div class="card-glow"></div><h3>UI/UX Logic</h3><p>Pure code design systems derived from high fidelity design assets.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="400"><div class="card-glow"></div><h3>SEO Mastery</h3><p>Search pipeline optimization based on established algorithms.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="500"><div class="card-glow"></div><h3>Maintenance</h3><p>Longitudinal maintenance guarantee and security scanning audit cycle.</p></div>
            </div>
        </div>
    </section>
"""

skills_content = """
    <section class="section" id="skills">
        <div class="container">
            <div data-aos="fade-up" style="text-align:center;"><h2 class="section-title">Tech Stack</h2></div>
            <div class="skills-grid">
                <div class="skill-card wordpress" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-wordpress"></i></div><h4>WordPress</h4></div><div class="header-right"><span class="skill-percentage">95%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 95%;"></div></div></div>
                <div class="skill-card javascript" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-js"></i></div><h4>JavaScript</h4></div><div class="header-right"><span class="skill-percentage">90%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 90%;"></div></div></div>
                <div class="skill-card react" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-react"></i></div><h4>React.js</h4></div><div class="header-right"><span class="skill-percentage">88%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 88%;"></div></div></div>
                <div class="skill-card php" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-php"></i></div><h4>PHP</h4></div><div class="header-right"><span class="skill-percentage">85%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 85%;"></div></div></div>
                <div class="skill-card html" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-html5"></i></div><h4>HTML5</h4></div><div class="header-right"><span class="skill-percentage">98%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 98%;"></div></div></div>
                <div class="skill-card css" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-sass"></i></div><h4>SCSS/CSS</h4></div><div class="header-right"><span class="skill-percentage">92%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 92%;"></div></div></div>
                <div class="skill-card node" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-node-js"></i></div><h4>Node.js</h4></div><div class="header-right"><span class="skill-percentage">82%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 82%;"></div></div></div>
                <div class="skill-card tailwind" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-css3-alt"></i></div><h4>Tailwind</h4></div><div class="header-right"><span class="skill-percentage">90%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 90%;"></div></div></div>
                <div class="skill-card db" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fas fa-database"></i></div><h4>MySQL</h4></div><div class="header-right"><span class="skill-percentage">85%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 85%;"></div></div></div>
                <div class="skill-card git" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-github"></i></div><h4>Github</h4></div><div class="header-right"><span class="skill-percentage">88%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 88%;"></div></div></div>
                <div class="skill-card figma" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-figma"></i></div><h4>Figma</h4></div><div class="header-right"><span class="skill-percentage">80%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 80%;"></div></div></div>
                <div class="skill-card firebase" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fas fa-fire"></i></div><h4>Firebase</h4></div><div class="header-right"><span class="skill-percentage">75%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 75%;"></div></div></div>
            </div>
        </div>
    </section>
"""

projects_content = """
    <section class="section" id="projects" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div data-aos="fade-up"><h2 class="section-title">Portfolio</h2></div>
            <div class="projects-grid">
                <div class="project-card" data-aos="zoom-in"><div class="project-img"></div><div class="project-info"><h3>Corporate</h3><p>Fast enterprise custom deployments.</p><div class="project-btns"><button>Demo</button></div></div></div>
                <div class="project-card" data-aos="zoom-in"><div class="project-img"></div><div class="project-info"><h3>Ecom</h3><p>Robust shopping portal framework.</p><div class="project-btns"><button>Demo</button></div></div></div>
                <div class="project-card" data-aos="zoom-in"><div class="project-img"></div><div class="project-info"><h3>SaaS</h3><p>Application management suite code.</p><div class="project-btns"><button>Demo</button></div></div></div>
            </div>
        </div>
    </section>
"""

blog_content = """
    <section class="section" id="blog">
        <div class="container">
            <div data-aos="fade-up"><h2 class="section-title">Blog</h2></div>
            <div class="blog-grid">
                <div class="blog-card" data-aos="fade-up"><div class="blog-img"></div><div class="blog-content"><h3>Next Gen Web</h3><p>Modern routing efficiency.</p></div></div>
                <div class="blog-card" data-aos="fade-up"><div class="blog-img"></div><div class="blog-content"><h3>CSS Mastery</h3><p>Fluid layouts and mechanics.</p></div></div>
                <div class="blog-card" data-aos="fade-up"><div class="blog-img"></div><div class="blog-content"><h3>Security Ops</h3><p>Isolation verification systems.</p></div></div>
            </div>
        </div>
    </section>
"""

testimonials_content = """
    <section class="section" id="testimonials" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container"><div style="text-align:center;" data-aos="fade-up"><h2 class="section-title">Client Verification</h2></div>
            <div class="services-grid">
                <div class="service-card" data-aos="fade-up"><div class="card-glow"></div><p>"Phenomenal developer."</p><h4>S. Jenkins</h4></div>
                <div class="service-card" data-aos="fade-up"><div class="card-glow"></div><p>"Highly efficient."</p><h4>M. Sterling</h4></div>
                <div class="service-card" data-aos="fade-up"><div class="card-glow"></div><p>"Delivered early."</p><h4>D. Roberts</h4></div>
            </div>
        </div>
    </section>
"""

contact_content = """
    <section class="section" id="contact">
        <div class="container">
            <div class="contact-grid" data-aos="fade-up">
                <div class="contact-form-wrapper">
                    <form class="contact-form"><div class="form-row"><input type="text" placeholder="Name" required><input type="email" placeholder="Email" required></div><textarea placeholder="Scope" rows="6"></textarea><button type="submit" class="btn-primary">Initiate</button></form>
                </div>
                <div class="contact-map"><iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d233667.8223908687!2d90.27923991057245!3d23.78088745621183!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3755b8b087026b81%3A0x8fa563bbdd5904c2!2sDhaka!5e0!3m2!1sen!2sbd!4v1683921093091!5m2!1sen!2sbd"></iframe></div>
            </div>
        </div>
    </section>
"""

index_content = f"<main>{hero_content}{about_content}{services_content}{skills_content}{projects_content}{blog_content}{testimonials_content}{contact_content}</main>"

pages = {
    "index.html": index_content,
    "about.html": f'<main style="padding-top: 80px;">{about_content}</main>',
    "services.html": f'<main style="padding-top: 80px;">{services_content}</main>',
    "skills.html": f'<main style="padding-top: 80px;">{skills_content}</main>',
    "projects.html": f'<main style="padding-top: 80px;">{projects_content}</main>',
    "blog.html": f'<main style="padding-top: 80px;">{blog_content}</main>',
    "testimonials.html": f'<main style="padding-top: 80px;">{testimonials_content}</main>',
    "contact.html": f'<main style="padding-top: 80px;">{contact_content}</main>'
}

for filename, content in pages.items():
    page_header = header.replace(f'href="{filename}"', f'href="{filename}" class="active"')
    with open(filename, "w") as f:
        f.write(page_header + content + footer)
    print(f"GeneratedV9_Roller {filename}")
