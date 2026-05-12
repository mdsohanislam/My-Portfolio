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
    <!-- Professional Footer with Explicit CTA Container -->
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
                    Hi, I am MS Sohan Islam Piash. I craft premium, high-performance web experiences. From pixel-perfect frontends to robust backend architectures.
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
                    <p class="about-lead">Expert WordPress developer passionate about delivering value through clean, performant, and modern code architecture.</p>
                    <p>I specialize in converting design systems into dynamic user interfaces. With robust foundation in custom plugins, theme engine optimizations, and complex WooCommerce setups.</p>
                    <p>Over 5+ years delivering high-profile agency partnerships and independent contracts globally.</p>
                    <div class="about-stats">
                        <div class="stat-item"><h3>5+</h3><p>Years Exp</p></div>
                        <div class="stat-item"><h3>150+</h3><p>Projects</p></div>
                        <div class="stat-item"><h3>100%</h3><p>Happy</p></div>
                    </div>
                </div>
                <div class="about-image-container" data-aos="fade-left">
                    <img src="about-img.png" alt="About Working Scenario" class="about-img">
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
                <p class="section-subtitle">Scalable, modern solutions designed specifically for your growth targets.</p>
            </div>
            
            <div class="services-grid">
                <div class="service-card" data-aos="zoom-in" data-aos-delay="100"><div class="card-glow"></div><h3>WordPress Solutions</h3><p>Advanced custom ecosystems and plugin engineering.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="200"><div class="card-glow"></div><h3>Frontend Development</h3><p>Ultra-fast React interfaces powering rich UX.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="300"><div class="card-glow"></div><h3>Backend Architecture</h3><p>Modern DB orchestration and scalable node stacks.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="400"><div class="card-glow"></div><h3>UI/UX Implementation</h3><p>Flawless transitions from prototype to live render.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="500"><div class="card-glow"></div><h3>SEO Excellence</h3><p>Strategic organic search domination schemas.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="600"><div class="card-glow"></div><h3>Ongoing Operations</h3><p>Critical DevOps, monitoring and safe patching.</p></div>
            </div>
        </div>
    </section>
"""

skills_content = """
    <section class="section" id="skills">
        <div class="container">
            <div data-aos="fade-up" style="text-align: center;">
                <h2 class="section-title">My Proficiencies</h2>
                <p class="section-subtitle" style="margin-inline:auto;">Quantifiable technical expertise acquired through real-world enterprise deployment.</p>
            </div>

            <div class="skills-layout">
                <div class="skill-column-one" data-aos="fade-right">
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fab fa-wordpress"></i> WordPress Core</div><span class="skill-percent">95%</span></div>
                        <div class="progress-line"><span style="width: 95%;"></span></div>
                    </div>
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fab fa-react"></i> React JS / Next</div><span class="skill-percent">88%</span></div>
                        <div class="progress-line"><span style="width: 88%;"></span></div>
                    </div>
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fab fa-js"></i> JavaScript (ES6+)</div><span class="skill-percent">92%</span></div>
                        <div class="progress-line"><span style="width: 92%;"></span></div>
                    </div>
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fab fa-php"></i> PHP / Laravel</div><span class="skill-percent">85%</span></div>
                        <div class="progress-line"><span style="width: 85%;"></span></div>
                    </div>
                </div>
                <div class="skill-column-two" data-aos="fade-left">
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fab fa-sass"></i> CSS3 / SCSS</div><span class="skill-percent">90%</span></div>
                        <div class="progress-line"><span style="width: 90%;"></span></div>
                    </div>
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fab fa-node-js"></i> Node JS Ecosystem</div><span class="skill-percent">80%</span></div>
                        <div class="progress-line"><span style="width: 80%;"></span></div>
                    </div>
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fas fa-database"></i> SQL / NoSQL</div><span class="skill-percent">84%</span></div>
                        <div class="progress-line"><span style="width: 84%;"></span></div>
                    </div>
                    <div class="skill-bar-item">
                        <div class="skill-info"><div class="skill-name"><i class="fab fa-figma"></i> UI/UX Fidelity</div><span class="skill-percent">88%</span></div>
                        <div class="progress-line"><span style="width: 88%;"></span></div>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

projects_content = """
    <section class="section" id="projects" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div data-aos="fade-up">
                <h2 class="section-title">Featured Projects</h2>
                <p class="section-subtitle">A rigorous curation of flagship production builds engineered for velocity and scalability.</p>
            </div>

            <div class="projects-grid">
                <div class="project-card" data-aos="zoom-in-up"><div class="project-img"></div><div class="project-info"><h3>Corporate Fintech</h3><p>Massive enterprise solution.</p><div class="project-btns"><button>Demo</button><button>Source</button></div></div></div>
                <div class="project-card" data-aos="zoom-in-up" data-aos-delay="100"><div class="project-img"></div><div class="project-info"><h3>Retail E-Commerce</h3><p>Optimized heavy traffic portal.</p><div class="project-btns"><button>Demo</button><button>Source</button></div></div></div>
                <div class="project-card" data-aos="zoom-in-up" data-aos-delay="200"><div class="project-img"></div><div class="project-info"><h3>Properties SaaS</h3><p>Subscription asset hub.</p><div class="project-btns"><button>Demo</button><button>Source</button></div></div></div>
                <div class="project-card" data-aos="zoom-in-up" data-aos-delay="300"><div class="project-img"></div><div class="project-info"><h3>Learning Ecosystem</h3><p>Adaptive Ed-Tech platform.</p><div class="project-btns"><button>Demo</button><button>Source</button></div></div></div>
                <div class="project-card" data-aos="zoom-in-up" data-aos-delay="400"><div class="project-img"></div><div class="project-info"><h3>Decentralized Hub</h3><p>Crypto monitoring utility.</p><div class="project-btns"><button>Demo</button><button>Source</button></div></div></div>
                <div class="project-card" data-aos="zoom-in-up" data-aos-delay="500"><div class="project-img"></div><div class="project-info"><h3>Creative Portfolio</h3><p>Highly interactive canvas.</p><div class="project-btns"><button>Demo</button><button>Source</button></div></div></div>
            </div>
        </div>
    </section>
"""

blog_content = """
    <section class="section" id="blog">
        <div class="container">
            <div data-aos="fade-up">
                <h2 class="section-title">Latest Blog</h2>
                <p class="section-subtitle">Technical breakdowns and theoretical workflows.</p>
            </div>
            <div class="blog-grid">
                <div class="blog-card" data-aos="fade-up"><div class="blog-img"><span class="date">Nov 2026</span></div><div class="blog-content"><span class="category">Core</span><h3>Headless Architectures</h3><p>Disentangling the monolith.</p><a href="#" class="read-more">Read →</a></div></div>
                <div class="blog-card" data-aos="fade-up" data-aos-delay="100"><div class="blog-img"><span class="date">Oct 2026</span></div><div class="blog-content"><span class="category">Layout</span><h3>SCSS Composition</h3><p>Scalable css variables.</p><a href="#" class="read-more">Read →</a></div></div>
                <div class="blog-card" data-aos="fade-up" data-aos-delay="200"><div class="blog-img"><span class="date">Oct 2026</span></div><div class="blog-content"><span class="category">Security</span><h3>Encryption Layer</h3><p>Locking API end routes.</p><a href="#" class="read-more">Read →</a></div></div>
            </div>
        </div>
    </section>
"""

testimonials_content = """
    <section class="section" id="testimonials" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align: center;" data-aos="fade-up"><h2 class="section-title">Reviews</h2></div>
            <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px;">
                <div class="service-card" data-aos="fade-up"><p style="font-style:italic;">Absolute pro. Elevated our stack immediately.</p><h4>Sarah - CEO</h4></div>
                <div class="service-card" data-aos="fade-up" data-aos-delay="100"><p style="font-style:italic;">Code clarity is unparalleled.</p><h4>Mike - VP</h4></div>
                <div class="service-card" data-aos="fade-up" data-aos-delay="200"><p style="font-style:italic;">Delivered early. Phenomenal.</p><h4>Emily - Director</h4></div>
            </div>
        </div>
    </section>
"""

contact_content = """
    <section class="section" id="contact">
        <div class="container">
            <div data-aos="fade-up" style="text-align: center;">
                <h2 class="section-title">Contact Us</h2>
                <p class="section-subtitle" style="margin-inline:auto;">Execute a reach-out. Let's initiate discovery protocols.</p>
            </div>
            <div data-aos="fade-up" data-aos-delay="100">
                <form action="#" method="POST" class="contact-form">
                    <div class="form-row"><input type="text" placeholder="First Name"><input type="text" placeholder="Last Name"></div>
                    <div class="form-row"><input type="email" placeholder="Email Address"><input type="tel" placeholder="Phone"></div>
                    <input type="text" placeholder="Subject">
                    <textarea placeholder="Write scope..." rows="8"></textarea>
                    <button type="submit" class="btn-primary">Dispatch <i class="fas fa-paper-plane" style="margin-left: 8px;"></i></button>
                </form>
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
    print(f"Rebuilt {filename}")
