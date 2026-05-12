import os

# Version 8 injecting Typed.js library and logic
header = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MS Sohan Islam Piash | Portfolio</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
    <link rel="stylesheet" href="./assets/css/style.css">
    <style>
        /* Smooth cursor styling for Typed effect */
        .typed-cursor {
            color: var(--primary);
            font-weight: bold;
            font-size: 1em;
        }
    </style>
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
                <div class="footer-links"><h4>Explore</h4><ul><li><a href="index.html">Home</a></li><li><a href="about.html">About Me</a></li><li><a href="projects.html">Portfolio</a></li><li><a href="contact.html">Contact</a></li></ul></div>
                <div class="footer-links"><h4>Services</h4><ul><li><a href="#">Custom WordPress</a></li><li><a href="#">React Apps</a></li><li><a href="#">SEO Optimization</a></li></ul></div>
                <div class="footer-newsletter"><h4>Newsletter</h4><p>Get latest updates.</p><form class="newsletter-form"><input type="email" placeholder="Email"><button type="submit"><i class="fas fa-paper-plane"></i></button></form></div>
            </div>
        </div>
        <div class="footer-bottom"><div class="container flex-bottom"><p>&copy; 2026 MS Sohan Islam Piash.</p></div></div>
    </footer>

    <!-- Include scripts -->
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <!-- Typed.js CDN -->
    <script src="https://unpkg.com/typed.js@2.0.16/dist/typed.umd.js"></script>

    <script>
        AOS.init({duration: 800, once: true, offset: 50});

        // Mobile menu
        const btn = document.getElementById('mobile-toggle');
        const menu = document.getElementById('nav-menu');
        btn.addEventListener('click', () => {
            menu.classList.toggle('active');
            const icon = btn.querySelector('i');
            if(menu.classList.contains('active')) { icon.classList.replace('fa-bars', 'fa-times'); } 
            else { icon.classList.replace('fa-times', 'fa-bars'); }
        });

        // Rotating Text Typed Configuration for the word identified by user
        const typedElement = document.getElementById('rotating-word');
        if(typedElement) {
            new Typed('#rotating-word', {
                strings: ['WordPress', 'Frontend', 'Backend', 'React.js'],
                typeSpeed: 80,
                backSpeed: 40,
                backDelay: 1500,
                loop: true,
                cursorChar: '|'
            });
        }
    </script>
</body>
</html>"""

# Update Hero specifically inserting the span for automated typing
hero_content = """
    <section class="hero section">
        <div class="glow-1"></div><div class="glow-2"></div>
        <div class="container hero-content">
            <div class="hero-text" data-aos="fade-right">
                <span class="subtitle">WELCOME TO MY UNIVERSE</span>
                <h1>I'm a <span class="text-gradient">Full-Stack</span><br>
                <span id="rotating-word" style="color: #fff;"></span> Developer</h1>
                <p>Hi, I am MS Sohan Islam Piash. I craft premium, high-performance web experiences. From pixel-perfect frontends to robust backend architectures, let's build something extraordinary together.</p>
                <div class="hero-btns"><a href="projects.html" class="btn-primary">View Portfolio</a><a href="contact.html" class="btn-secondary">Download Resume</a></div>
            </div>
            <div class="hero-image" data-aos="fade-left"><div class="img-box"><img src="profile.jpg" alt="Profile"></div></div>
        </div>
    </section>
"""

about_content = """
    <section class="section" id="about">
        <div class="container">
            <div class="about-grid">
                <div class="about-content" data-aos="fade-right">
                    <h2 class="section-title">About Me</h2>
                    <p class="about-lead">Welcome! I am MS Sohan Islam Piash, a passionate Full-Stack WordPress Developer.</p>
                    <p>I specialize in creating custom WordPress themes, developing powerful plugins, and building robust web applications from scratch. With a strong foundation in both frontend and backend technologies, I can handle everything from pixel-perfect UI designs to complex database architectures.</p>
                    <div class="about-stats"><div class="stat-item"><h3>5+</h3><p>Years Exp</p></div><div class="stat-item"><h3>150+</h3><p>Projects</p></div><div class="stat-item"><h3>100%</h3><p>Score</p></div></div>
                </div>
                <div class="about-image-container" data-aos="fade-left"><img src="about-img.png" alt="Workspace" class="about-img"></div>
            </div>
        </div>
    </section>
"""

services_content = """
    <section class="section" id="services" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align: center;" data-aos="fade-up"><h2 class="section-title">What I Do</h2><p class="section-subtitle">Comprehensive range of dynamic web solutions.</p></div>
            <div class="services-grid">
                <div class="service-card" data-aos="zoom-in"><div class="card-glow"></div><h3>WordPress Solutions</h3><p>Custom themes, advanced plugins, E-commerce architecture optimized specifically.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="100"><div class="card-glow"></div><h3>Frontend Development</h3><p>Responsive dynamic React apps utilizing modern tech stacks.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="200"><div class="card-glow"></div><h3>Backend Architecture</h3><p>Robust server infrastructure and database normalization patterns.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="300"><div class="card-glow"></div><h3>UI/UX Implementation</h3><p>Precise Figma translation guaranteed perfectly pixel accurate.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="400"><div class="card-glow"></div><h3>SEO Excellence</h3><p>Top search position strategies using modern core vitals monitoring.</p></div>
                <div class="service-card" data-aos="zoom-in" data-aos-delay="500"><div class="card-glow"></div><h3>Operations Support</h3><p>Long term managed security, DevOps maintenance and auditing.</p></div>
            </div>
        </div>
    </section>
"""

skills_content = """
    <section class="section" id="skills">
        <div class="container">
            <div data-aos="fade-up" style="text-align:center;"><h2 class="section-title">Technical Stack</h2></div>
            <div class="skills-grid">
                <div class="skill-card wordpress" data-aos="fade-up"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-wordpress"></i></div><h4>WordPress</h4></div><div class="header-right"><span class="skill-percentage">95%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 95%;"></div></div></div>
                <div class="skill-card javascript" data-aos="fade-up" data-aos-delay="50"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-js"></i></div><h4>JavaScript</h4></div><div class="header-right"><span class="skill-percentage">90%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 90%;"></div></div></div>
                <div class="skill-card react" data-aos="fade-up" data-aos-delay="100"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-react"></i></div><h4>React.js</h4></div><div class="header-right"><span class="skill-percentage">88%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 88%;"></div></div></div>
                <div class="skill-card php" data-aos="fade-up" data-aos-delay="150"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-php"></i></div><h4>PHP</h4></div><div class="header-right"><span class="skill-percentage">85%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 85%;"></div></div></div>
                <div class="skill-card html" data-aos="fade-up" data-aos-delay="200"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-html5"></i></div><h4>HTML5</h4></div><div class="header-right"><span class="skill-percentage">98%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 98%;"></div></div></div>
                <div class="skill-card css" data-aos="fade-up" data-aos-delay="250"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-sass"></i></div><h4>SCSS/CSS</h4></div><div class="header-right"><span class="skill-percentage">92%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 92%;"></div></div></div>
                <div class="skill-card node" data-aos="fade-up" data-aos-delay="300"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-node-js"></i></div><h4>Node.js</h4></div><div class="header-right"><span class="skill-percentage">82%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 82%;"></div></div></div>
                <div class="skill-card tailwind" data-aos="fade-up" data-aos-delay="350"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-css3-alt"></i></div><h4>Tailwind</h4></div><div class="header-right"><span class="skill-percentage">90%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 90%;"></div></div></div>
                <div class="skill-card db" data-aos="fade-up" data-aos-delay="400"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fas fa-database"></i></div><h4>MySQL</h4></div><div class="header-right"><span class="skill-percentage">85%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 85%;"></div></div></div>
                <div class="skill-card git" data-aos="fade-up" data-aos-delay="450"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-github"></i></div><h4>Github</h4></div><div class="header-right"><span class="skill-percentage">88%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 88%;"></div></div></div>
                <div class="skill-card figma" data-aos="fade-up" data-aos-delay="500"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-figma"></i></div><h4>Figma</h4></div><div class="header-right"><span class="skill-percentage">80%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 80%;"></div></div></div>
                <div class="skill-card firebase" data-aos="fade-up" data-aos-delay="550"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fas fa-fire"></i></div><h4>Firebase</h4></div><div class="header-right"><span class="skill-percentage">75%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 75%;"></div></div></div>
            </div>
        </div>
    </section>
"""

projects_content = """
    <section class="section" id="projects" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div data-aos="fade-up"><h2 class="section-title">Portfolio</h2></div>
            <div class="projects-grid">
                <div class="project-card" data-aos="zoom-in"><div class="project-img"></div><div class="project-info"><h3>Corporate Portal</h3><p>Modern Custom WP theme engineered for enterprise reliability.</p><div class="project-btns"><button>Demo</button><button>Code</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="100"><div class="project-img"></div><div class="project-info"><h3>E-Commerce App</h3><p>WooCommerce scalable engine with custom gateways hooked up.</p><div class="project-btns"><button>Demo</button><button>Code</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="200"><div class="project-img"></div><div class="project-info"><h3>Properties SaaS</h3><p>Real estate mapping search platform with secure database storage.</p><div class="project-btns"><button>Demo</button><button>Code</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="300"><div class="project-img"></div><div class="project-info"><h3>LMS Portal</h3><p>Student customized dashboard engine powered by Next and Node.</p><div class="project-btns"><button>Demo</button><button>Code</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="400"><div class="project-img"></div><div class="project-info"><h3>Finance Dashboard</h3><p>Realtime metrics visualize using robust D3 charting systems.</p><div class="project-btns"><button>Demo</button><button>Code</button></div></div></div>
                <div class="project-card" data-aos="zoom-in" data-aos-delay="500"><div class="project-img"></div><div class="project-info"><h3>Hospital Manager</h3><p>Complex HIPAA compliant records retention management console.</p><div class="project-btns"><button>Demo</button><button>Code</button></div></div></div>
            </div>
        </div>
    </section>
"""

blog_content = """
    <section class="section" id="blog">
        <div class="container">
            <div data-aos="fade-up"><h2 class="section-title">Insights</h2></div>
            <div class="blog-grid">
                <div class="blog-card" data-aos="fade-up"><div class="blog-img"><span class="date">2026</span></div><div class="blog-content"><h3><a href="#">Headless React</a></h3><p>Modern API routing optimization tips.</p></div></div>
                <div class="blog-card" data-aos="fade-up" data-aos-delay="100"><div class="blog-img"><span class="date">2026</span></div><div class="blog-content"><h3><a href="#">Grid Layouts</a></h3><p>Complex token flow implementations.</p></div></div>
                <div class="blog-card" data-aos="fade-up" data-aos-delay="200"><div class="blog-img"><span class="date">2026</span></div><div class="blog-content"><h3><a href="#">Security Protocols</a></h3><p>Locking backend PHP configurations.</p></div></div>
            </div>
        </div>
    </section>
"""

testimonials_content = """
    <section class="section" id="testimonials" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div data-aos="fade-up" style="text-align:center;"><h2 class="section-title">Reviews</h2></div>
            <div class="services-grid">
                <div class="service-card" data-aos="fade-up"><div class="card-glow"></div><p>"Phenomenal Developer."</p><h4>Sarah J.</h4></div>
                <div class="service-card" data-aos="fade-up" data-aos-delay="100"><div class="card-glow"></div><p>"Highly reliable engine."</p><h4>Michael C.</h4></div>
                <div class="service-card" data-aos="fade-up" data-aos-delay="200"><div class="card-glow"></div><p>"Unmatched speed."</p><h4>Emily R.</h4></div>
            </div>
        </div>
    </section>
"""

contact_content = """
    <section class="section" id="contact">
        <div class="container">
            <div class="contact-grid" data-aos="fade-up">
                <div class="contact-form-wrapper">
                    <form class="contact-form">
                        <div class="form-row"><input type="text" placeholder="Name" required><input type="email" placeholder="Email" required></div>
                        <input type="text" placeholder="Subject"><textarea placeholder="Message" rows="6"></textarea>
                        <button type="submit" class="btn-primary">Send Sync</button>
                    </form>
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
    print(f"CompleteV8_Typing {filename}")
