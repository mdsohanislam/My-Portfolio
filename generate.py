import os

header = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MS Sohan Islam Piash | Portfolio</title>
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
                <li><a href="testimonials.html">Reviews</a></li>
                <li><a href="contact.html">Contact</a></li>
            </ul>
            <button class="mobile-toggle" id="mobile-toggle" data-aos="fade-down">
                ☰
            </button>
        </div>
    </header>
"""

footer = """
    <!-- Footer -->
    <footer class="footer" data-aos="fade-in">
        <div class="container">
            <h2>Piash<span>.</span></h2>
            <p>Building premium web experiences with modern technologies.</p>
            <div class="copyright">
                <p>© 2026 MS Sohan Islam Piash. All rights reserved.</p>
            </div>
        </div>
    </footer>

    <!-- AOS Animation Script -->
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <script>
        AOS.init({
            duration: 800,
            once: false,
            offset: 100,
        });

        // Mobile Menu Toggle
        const btn = document.getElementById('mobile-toggle');
        const menu = document.getElementById('nav-menu');
        
        btn.addEventListener('click', () => {
            menu.classList.toggle('active');
        });
    </script>
</body>
</html>"""

pages = {
    "index.html": """
    <main>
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
                        Hi, I am MS Sohan Islam Piash. I craft premium, high-performance web experiences. From pixel-perfect frontends to robust backend architectures, let's build something extraordinary together.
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
    </main>
    """,

    "about.html": """
    <main style="padding-top: 80px;">
        <section class="section">
            <div class="container" style="max-width: 800px;">
                <h2 class="section-title" data-aos="fade-up">About Me</h2>
                <div data-aos="fade-up" data-aos-delay="100">
                    <p style="font-size: 1.2rem; margin-top: 40px; color: var(--text-gray);">
                        Welcome! I am MS Sohan Islam Piash, a passionate Full-Stack WordPress Developer. I specialize in creating custom WordPress themes, developing powerful plugins, and building robust web applications from scratch. With a strong foundation in both frontend and backend technologies, I can handle everything from pixel-perfect UI designs to complex database architectures.
                    </p>
                    <p style="font-size: 1.2rem; margin-top: 24px; color: var(--text-gray);">
                        Whether you need a dynamic custom WordPress theme built from Figma, an advanced WooCommerce setup, or custom API integrations, I've got you covered. My goal is to deliver performant, secure, and easily manageable websites that help businesses grow and succeed online. I am continuously learning and staying up to date with the latest modern web technologies.
                    </p>
                </div>
            </div>
        </section>
    </main>
    """,

    "services.html": """
    <main style="padding-top: 80px;">
        <section class="section" style="background: rgba(15, 23, 42, 0.5);">
            <div class="container">
                <div style="text-align: center;" data-aos="fade-up">
                    <h2 class="section-title">What I Do</h2>
                    <p class="section-subtitle">I offer a wide range of web development services to help you establish a strong digital presence.</p>
                </div>
                
                <div class="services-grid">
                    <div class="service-card" data-aos="zoom-in" data-aos-delay="100">
                        <div class="card-glow"></div>
                        <h3>WordPress Solutions</h3>
                        <p>Custom theme and plugin development, Headless WP architecture, and E-commerce integrations.</p>
                    </div>
                    
                    <div class="service-card" data-aos="zoom-in" data-aos-delay="200">
                        <div class="card-glow"></div>
                        <h3>Frontend Development</h3>
                        <p>Building responsive, high-performance web applications using modern technologies like React and Vue.</p>
                    </div>

                    <div class="service-card" data-aos="zoom-in" data-aos-delay="300">
                        <div class="card-glow"></div>
                        <h3>Backend Architecture</h3>
                        <p>Creating robust APIs and backend systems using Node.js, PHP, and modern database solutions.</p>
                    </div>

                    <div class="service-card" data-aos="zoom-in" data-aos-delay="400">
                        <div class="card-glow"></div>
                        <h3>UI/UX Implementation</h3>
                        <p>Translating Figma designs into pixel-perfect, interactive, and accessible user interfaces.</p>
                    </div>
                </div>
            </div>
        </section>
    </main>
    """,

    "skills.html": """
    <main style="padding-top: 80px;">
        <section class="section">
            <div class="container">
                <div data-aos="fade-up">
                    <h2 class="section-title">Skills</h2>
                    <p class="section-subtitle">These are the technologies I've worked with</p>
                </div>

                <div class="skills-grid">
                    <div class="skill-card wordpress" data-aos="flip-left" data-aos-delay="100">
                        <div class="icon">WP</div>
                        <h4>WordPress</h4>
                    </div>
                    
                    <div class="skill-card javascript" data-aos="flip-left" data-aos-delay="200">
                        <div class="icon">JS</div>
                        <h4>JavaScript</h4>
                    </div>

                    <div class="skill-card react" data-aos="flip-left" data-aos-delay="300">
                        <div class="icon">Re</div>
                        <h4>React.js</h4>
                    </div>

                    <div class="skill-card php" data-aos="flip-left" data-aos-delay="400">
                        <div class="icon">PHP</div>
                        <h4>PHP</h4>
                    </div>

                    <div class="skill-card html" data-aos="flip-left" data-aos-delay="500">
                        <div class="icon">H5</div>
                        <h4>HTML5</h4>
                    </div>

                    <div class="skill-card css" data-aos="flip-left" data-aos-delay="600">
                        <div class="icon">C3</div>
                        <h4>CSS3/SCSS</h4>
                    </div>
                </div>
            </div>
        </section>
    </main>
    """,

    "projects.html": """
    <main style="padding-top: 80px;">
        <section class="section" style="background: rgba(15, 23, 42, 0.5);">
            <div class="container">
                <div data-aos="fade-up">
                    <h2 class="section-title">Projects</h2>
                    <p class="section-subtitle">Check out some of my recent work</p>
                </div>

                <div class="projects-grid">
                    <div class="project-card" data-aos="zoom-in-up" data-aos-delay="100">
                        <div class="project-img"></div>
                        <div class="project-info">
                            <h3>Corporate Business Site</h3>
                            <p>A blazing fast custom WordPress architecture.</p>
                            <div class="project-btns">
                                <button>Demo</button>
                                <button>Code</button>
                            </div>
                        </div>
                    </div>

                    <div class="project-card" data-aos="zoom-in-up" data-aos-delay="200">
                        <div class="project-img"></div>
                        <div class="project-info">
                            <h3>E-Commerce Platform</h3>
                            <p>Full-stack WooCommerce integration with custom payment gateways.</p>
                            <div class="project-btns">
                                <button>Demo</button>
                                <button>Code</button>
                            </div>
                        </div>
                    </div>

                    <div class="project-card" data-aos="zoom-in-up" data-aos-delay="300">
                        <div class="project-img"></div>
                        <div class="project-info">
                            <h3>Real Estate Portal</h3>
                            <p>Advanced property search and dynamic custom post types mapping.</p>
                            <div class="project-btns">
                                <button>Demo</button>
                                <button>Code</button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>
    """,

    "testimonials.html": """
    <main style="padding-top: 80px;">
        <section class="section" style="position: relative; overflow: hidden;">
            <div style="position: absolute; top: 20%; left: 50%; width: 50%; height: 50%; background: rgba(139, 92, 246, 0.1); filter: blur(150px); border-radius: 50%; z-index: -1;"></div>
            
            <div class="container">
                <div style="text-align: center;" data-aos="fade-up">
                    <h2 class="section-title">Client Reviews</h2>
                    <p class="section-subtitle">Don't just take my word for it. Here's what my clients have to say about my work.</p>
                </div>

                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 30px;">
                    <div class="service-card" data-aos="fade-up" data-aos-delay="100" style="padding: 30px;">
                        <div style="color: var(--accent); font-size: 4rem; position: absolute; top: 10px; left: 20px; opacity: 0.2; font-family: serif;">"</div>
                        <p style="margin-top: 20px; margin-bottom: 30px; font-style: italic;">Sohan is an incredible developer. He completely transformed our corporate website, making it blazing fast and visually stunning. Highly recommended!</p>
                        <div style="display: flex; align-items: center; gap: 15px;">
                            <div style="width: 50px; height: 50px; border-radius: 50%; background: linear-gradient(to right, var(--primary), var(--accent)); display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 1.2rem;">S</div>
                            <div>
                                <h4 style="font-weight: bold;">Sarah Johnson</h4>
                                <p style="color: var(--primary); font-size: 0.9rem;">CEO at TechNova</p>
                            </div>
                        </div>
                    </div>
                    
                    <div class="service-card" data-aos="fade-up" data-aos-delay="200" style="padding: 30px;">
                        <div style="color: var(--accent); font-size: 4rem; position: absolute; top: 10px; left: 20px; opacity: 0.2; font-family: serif;">"</div>
                        <p style="margin-top: 20px; margin-bottom: 30px; font-style: italic;">His attention to detail and ability to solve complex backend problems is outstanding. The e-commerce site he built exceeded our expectations.</p>
                        <div style="display: flex; align-items: center; gap: 15px;">
                            <div style="width: 50px; height: 50px; border-radius: 50%; background: linear-gradient(to right, var(--primary), var(--accent)); display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 1.2rem;">M</div>
                            <div>
                                <h4 style="font-weight: bold;">Michael Chen</h4>
                                <p style="color: var(--primary); font-size: 0.9rem;">Founder, ShopLocal</p>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>
    </main>
    """,

    "contact.html": """
    <main style="padding-top: 80px;">
        <section class="section" style="background: rgba(15, 23, 42, 0.5);">
            <div class="container">
                <div data-aos="fade-up" style="text-align: center;">
                    <h2 class="section-title">Contact</h2>
                    <p class="section-subtitle">Submit the form below to get in touch with me</p>
                </div>

                <div data-aos="fade-up" data-aos-delay="100">
                    <form action="#" method="POST" class="contact-form">
                        <input type="text" name="name" placeholder="Enter your name" required>
                        <input type="email" name="email" placeholder="Enter your email" required>
                        <textarea name="message" placeholder="Enter your message" rows="8" required></textarea>
                        <button type="submit" class="btn-primary">Let's Talk</button>
                    </form>
                </div>
            </div>
        </section>
    </main>
    """
}

# Update navigation active state for each page
for filename, content in pages.items():
    page_header = header.replace(f'href="{filename}"', f'href="{filename}" class="active"')
    with open(filename, "w") as f:
        f.write(page_header + content + footer)
    print(f"Generated {filename}")
