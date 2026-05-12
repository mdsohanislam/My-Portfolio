import os

header = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MS Sohan Islam Piash | Portfolio</title>
    <!-- FontAwesome for Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <!-- AOS Animation CSS -->
    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
    <!-- Custom CSS -->
    <link rel="stylesheet" href="./assets/css/style.css">
</head>
<body>
    <!-- Header -->
    <header class="header">
        <div class="container nav-container">
            <div class="logo" data-aos="fade-down">
                <a href="index.html">Piash<span>.</span></a>
            </div>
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
            <button class="mobile-toggle" id="mobile-toggle" data-aos="fade-down">
                <i class="fas fa-bars"></i>
            </button>
        </div>
    </header>
"""

footer = """
    <!-- Professional Footer -->
    <footer class="footer">
        <div class="footer-cta-container">
            <div class="footer-cta" data-aos="zoom-in">
                <div class="cta-text">
                    <h2>Ready to build your next project?</h2>
                    <p>Let's collaborate to turn your vision into digital reality.</p>
                </div>
                <div class="cta-btn">
                    <a href="contact.html" class="btn-primary">Get In Touch <i class="fas fa-arrow-right" style="margin-left: 10px;"></i></a>
                </div>
            </div>
        </div>

        <div class="container footer-main">
            <div class="footer-brand" data-aos="fade-right">
                <div class="logo">Piash<span>.</span></div>
                <p>Passionate Full-Stack WordPress Developer crafting high-performance, scalable, and visually stunning web experiences.</p>
                <div class="social-icons">
                    <a href="#" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a>
                    <a href="#" aria-label="Twitter"><i class="fab fa-twitter"></i></a>
                    <a href="#" aria-label="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
                    <a href="#" aria-label="Github"><i class="fab fa-github"></i></a>
                </div>
            </div>
            
            <div class="footer-links-group" data-aos="fade-up">
                <div class="footer-links">
                    <h4>Explore</h4>
                    <ul>
                        <li><a href="index.html">Home</a></li>
                        <li><a href="about.html">About Me</a></li>
                        <li><a href="projects.html">Portfolio</a></li>
                        <li><a href="blog.html">Latest Blog</a></li>
                        <li><a href="contact.html">Contact</a></li>
                    </ul>
                </div>
                
                <div class="footer-links">
                    <h4>Services</h4>
                    <ul>
                        <li><a href="#">Custom WordPress</a></li>
                        <li><a href="#">React JS Apps</a></li>
                        <li><a href="#">E-commerce</a></li>
                        <li><a href="#">UI/UX Design</a></li>
                    </ul>
                </div>

                <div class="footer-newsletter">
                    <h4>Newsletter</h4>
                    <p>Subscribe to get updates on new insights.</p>
                    <form class="newsletter-form" onsubmit="event.preventDefault();">
                        <input type="email" placeholder="Enter your email" required>
                        <button type="submit" aria-label="Subscribe"><i class="fas fa-paper-plane"></i></button>
                    </form>
                </div>
            </div>
        </div>

        <div class="footer-bottom">
            <div class="container flex-bottom">
                <p>&copy; 2026 MS Sohan Islam Piash. All rights reserved.</p>
                <div class="legal-links">
                    <a href="#">Privacy Policy</a>
                    <a href="#">Terms</a>
                </div>
            </div>
        </div>
    </footer>

    <!-- AOS Animation Script -->
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        AOS.init({
            duration: 800,
            once: true,
            offset: 50,
        });

        // Mobile Menu Toggle
        const btn = document.getElementById('mobile-toggle');
        const menu = document.getElementById('nav-menu');
        
        btn.addEventListener('click', () => {
            menu.classList.toggle('active');
            const icon = btn.querySelector('i');
            if(menu.classList.contains('active')) {
                icon.classList.remove('fa-bars');
                icon.classList.add('fa-times');
            } else {
                icon.classList.remove('fa-times');
                icon.classList.add('fa-bars');
            }
        });
    </script>
</body>
</html>"""

hero_content = """
    <section class="hero section">
        <div class="glow-1"></div>
        <div class="glow-2"></div>
        <div class="container hero-content">
            <div class="hero-text" data-aos="fade-right">
                <span class="subtitle">Welcome to my universe</span>
                <h1>
                    I'm a <span class="text-gradient">Full-Stack</span><br>
                    WordPress Developer
                </h1>
                <p>
                    Hi, I am MS Sohan Islam Piash. I craft premium, high-performance web experiences with precision.
                </p>
                <div class="hero-btns">
                    <a href="projects.html" class="btn-primary">View Portfolio</a>
                    <a href="contact.html" class="btn-secondary">Download Resume</a>
                </div>
            </div>
            <div class="hero-image" data-aos="fade-left">
                <div class="img-box">
                    <img src="profile.jpg" alt="Profile Image">
                </div>
            </div>
        </div>
    </section>
"""

about_content = """
    <section class="section" id="about">
        <div class="container">
            <div class="about-grid">
                <div class="about-content" data-aos="fade-right">
                    <h2 class="section-title">About Me</h2>
                    <p class="about-lead">Expert WordPress developer delivering elite modern code.</p>
                    <p>Translating high-fidelity designs into interactive products. Custom system architect.</p>
                    <div class="about-stats">
                        <div class="stat-item"><h3>5+</h3><p>Years</p></div>
                        <div class="stat-item"><h3>150+</h3><p>Done</p></div>
                        <div class="stat-item"><h3>100%</h3><p>Score</p></div>
                    </div>
                </div>
                <div class="about-image-container" data-aos="fade-left">
                    <img src="about-img.png" alt="Scenario" class="about-img">
                </div>
            </div>
        </div>
    </section>
"""

services_content = """
    <section class="section" id="services" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align: center;" data-aos="fade-up">
                <h2 class="section-title">What I Do</h2>
                <p class="section-subtitle">Premium structural engineering for the modern dynamic web.</p>
            </div>
            
            <div class="services-grid">
                <div class="service-card" data-aos="zoom-in"><div class="card-glow"></div><h3>WordPress Solutions</h3><p>Enterprise-grade ecosystems built via robust plugin integration workflows.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="100"><div class="card-glow"></div><h3>Frontend Development</h3><p>Lightning rendering speeds with Next and React reactivity modules.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="200"><div class="card-glow"></div><h3>Backend Orchestration</h3><p>Microservice endpoints and rigid asynchronous database infrastructure management.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="300"><div class="card-glow"></div><h3>UI/UX Execution</h3><p>Pixel fidelity guaranteed translation spanning all viewport spectrum breakpoints.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="400"><div class="card-glow"></div><h3>Optimization Strategy</h3><p>Drilling render latency metrics straight into sub-second performance tiering.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="500"><div class="card-glow"></div><h3>Lifecycle Operations</h3><p>DevOps monitoring, safety-first staging deploys, and automated backups.</p></div>
            </div>
        </div>
    </section>
"""

skills_content = """
    <section class="section" id="skills">
        <div class="container">
            <div data-aos="fade-up" style="text-align: center;">
                <h2 class="section-title">Technical Proficiencies</h2>
            </div>
            <div class="skills-layout">
                <div class="skill-column-one" data-aos="fade-right">
                    <div class="skill-bar-item"><div class="skill-info"><div class="skill-name"><i class="fab fa-wordpress"></i> WordPress</div><span class="skill-percent">95%</span></div><div class="progress-line"><span style="width: 95%;"></span></div></div>
                    <div class="skill-bar-item"><div class="skill-info"><div class="skill-name"><i class="fab fa-react"></i> React / Next</div><span class="skill-percent">88%</span></div><div class="progress-line"><span style="width: 88%;"></span></div></div>
                    <div class="skill-bar-item"><div class="skill-info"><div class="skill-name"><i class="fab fa-js"></i> JS / TS</div><span class="skill-percent">92%</span></div><div class="progress-line"><span style="width: 92%;"></span></div></div>
                </div>
                <div class="skill-column-two" data-aos="fade-left">
                    <div class="skill-bar-item"><div class="skill-info"><div class="skill-name"><i class="fab fa-sass"></i> SCSS / CSS</div><span class="skill-percent">90%</span></div><div class="progress-line"><span style="width: 90%;"></span></div></div>
                    <div class="skill-bar-item"><div class="skill-info"><div class="skill-name"><i class="fas fa-database"></i> SQL / NoSQL</div><span class="skill-percent">84%</span></div><div class="progress-line"><span style="width: 84%;"></span></div></div>
                    <div class="skill-bar-item"><div class="skill-info"><div class="skill-name"><i class="fab fa-node-js"></i> Node Env</div><span class="skill-percent">82%</span></div><div class="progress-line"><span style="width: 82%;"></span></div></div>
                </div>
            </div>
        </div>
    </section>
"""

projects_content = """
    <section class="section" id="projects" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div data-aos="fade-up">
                <h2 class="section-title">Production Pipeline</h2>
                <p class="section-subtitle">Curation of rigorous flagship deployments sharing visual tier consistency.</p>
            </div>
            <div class="projects-grid">
                <div class="project-card" data-aos="zoom-in"><div class="project-img"></div><div class="project-info"><h3>Fintech Global</h3><p>Scaling heavy enterprise data.</p><div class="project-btns"><button>Demo</button><button>Repo</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="100"><div class="project-img"></div><div class="project-info"><h3>Alpha Shop</h3><p>Peak velocity ecom flow.</p><div class="project-btns"><button>Demo</button><button>Repo</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="200"><div class="project-img"></div><div class="project-info"><h3>Vault Asset</h3><p>Secure encrypted dashboard.</p><div class="project-btns"><button>Demo</button><button>Repo</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="300"><div class="project-img"></div><div class="project-info"><h3>Smart Learn</h3><p>Modular learning mesh.</p><div class="project-btns"><button>Demo</button><button>Repo</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="400"><div class="project-img"></div><div class="project-info"><h3>Orbit Hub</h3><p>SaaS distribution cloud.</p><div class="project-btns"><button>Demo</button><button>Repo</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="500"><div class="project-img"></div><div class="project-info"><h3>Vision Deck</h3><p>Custom dynamic visualization.</p><div class="project-btns"><button>Demo</button><button>Repo</button></div></div></div>
            </div>
        </div>
    </section>
"""

blog_content = """
    <section class="section" id="blog">
        <div class="container">
            <div data-aos="fade-up">
                <h2 class="section-title">Engineering Log</h2>
            </div>
            <div class="blog-grid">
                <div class="blog-card" data-aos="fade-up"><div class="blog-img"><span class="date">Nov 2026</span></div><div class="blog-content"><span class="category">Tech</span><h3>Monolith Decoupling</h3><p>Optimizing architecture latency.</p><a href="#" class="read-more">Access File →</a></div></div>
                <div class="blog-card" data-aos="fade-up" data-aos-delay="100"><div class="blog-img"><span class="date">Oct 2026</span></div><div class="blog-content"><span class="category">Code</span><h3>SCSS Variable Grid</h3><p>Systematic token structures.</p><a href="#" class="read-more">Access File →</a></div></div>
                <div class="blog-card" data-aos="fade-up" data-aos-delay="200"><div class="blog-img"><span class="date">Oct 2026</span></div><div class="blog-content"><span class="category">Safe</span><h3>Encrypted Layers</h3><p>Hardening endpoint requests.</p><a href="#" class="read-more">Access File →</a></div></div>
            </div>
        </div>
    </section>
"""

testimonials_content = """
    <section class="section" id="testimonials" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align: center;" data-aos="fade-up"><h2 class="section-title">Client Verification</h2></div>
            <div class="services-grid"> <!-- Using same logic wrapper requested -->
                <div class="service-card" data-aos="fade-up"><div class="card-glow"></div><p style="font-style:italic;">Elevated entire digital infrastructure in weeks.</p><h4>Sarah Jenkins - TechNova CEO</h4></div>
                <div class="service-card" data-aos="fade-up" data-aos-delay="100"><div class="card-glow"></div><p style="font-style:italic;">Uncompromising engineering standards and clarity.</p><h4>Michael Sterling - Forge VP</h4></div>
                <div class="service-card" data-aos="fade-up" data-aos-delay="200"><div class="card-glow"></div><p style="font-style:italic;">Fastest execution deployment we have ever witnessed.</p><h4>D. Roberts - Prime Inc.</h4></div>
            </div>
        </div>
    </section>
"""

contact_content = """
    <section class="section" id="contact">
        <div class="container">
            <div data-aos="fade-up" style="text-align: center;">
                <h2 class="section-title">Contact Protocol</h2>
                <p class="section-subtitle" style="margin-inline:auto;">Ready to sync? Locate node or execute message transfer.</p>
            </div>
            
            <div class="contact-grid" data-aos="fade-up">
                <div class="contact-form-wrapper">
                    <form action="#" method="POST" class="contact-form">
                        <div class="form-row"><input type="text" placeholder="First Name" required><input type="text" placeholder="Last Name" required></div>
                        <div class="form-row"><input type="email" placeholder="Corporate Email" required><input type="tel" placeholder="Contact Node"></div>
                        <input type="text" placeholder="Subject Matrix" required>
                        <textarea placeholder="State transmission scope here..." rows="7" required></textarea>
                        <button type="submit" class="btn-primary">Initiate Sync <i class="fas fa-paper-plane" style="margin-left:10px;"></i></button>
                    </form>
                </div>
                <div class="contact-map">
                    <!-- Seamlessly embedded high-contrast map provider -->
                    <iframe src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d233667.8223908687!2d90.27923991057245!3d23.78088745621183!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3755b8b087026b81%3A0x8fa563bbdd5904c2!2sDhaka!5e0!3m2!1sen!2sbd!4v1683921093091!5m2!1sen!2sbd" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
                </div>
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
    print(f"Generated-V5 {filename}")
