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
    <!-- Space for Overlapping CTA -->
    <div style="height: 120px;"></div>
    
    <!-- Professional Footer -->
    <footer class="footer" data-aos="fade-up">
        <div class="container">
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
            <div class="footer-brand">
                <div class="logo">Piash<span>.</span></div>
                <p>Passionate Full-Stack WordPress Developer crafting high-performance, scalable, and visually stunning web experiences that drive business results.</p>
                <div class="social-icons">
                    <a href="#" aria-label="Facebook"><i class="fab fa-facebook-f"></i></a>
                    <a href="#" aria-label="Twitter"><i class="fab fa-twitter"></i></a>
                    <a href="#" aria-label="LinkedIn"><i class="fab fa-linkedin-in"></i></a>
                    <a href="#" aria-label="Github"><i class="fab fa-github"></i></a>
                </div>
            </div>
            
            <div class="footer-links-group">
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
                        <li><a href="#">SEO Optimization</a></li>
                    </ul>
                </div>

                <div class="footer-newsletter">
                    <h4>Newsletter</h4>
                    <p>Subscribe to get updates on my latest projects and web development insights.</p>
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
                    <a href="#">Terms of Service</a>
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
"""

about_content = """
    <section class="section" id="about">
        <div class="container" style="max-width: 800px;">
            <h2 class="section-title" data-aos="fade-up">About Me</h2>
            <div data-aos="fade-up" data-aos-delay="100">
                <p style="font-size: 1.2rem; margin-top: 40px; color: var(--text-gray);">
                    Welcome! I am MS Sohan Islam Piash, a passionate Full-Stack WordPress Developer. I specialize in creating custom WordPress themes, developing powerful plugins, and building robust web applications from scratch. With a strong foundation in both frontend and backend technologies, I can handle everything from pixel-perfect UI designs to complex database architectures.
                </p>
                <p style="font-size: 1.2rem; margin-top: 24px; color: var(--text-gray);">
                    Whether you need a dynamic custom WordPress theme built from Figma, an advanced WooCommerce setup, or custom API integrations, I've got you covered. My goal is to deliver performant, secure, and easily manageable websites that help businesses grow and succeed online. I am continuously learning and staying up to date with the latest modern web technologies.
                </p>
                <p style="font-size: 1.2rem; margin-top: 24px; color: var(--text-gray);">
                    I have over 5 years of experience working with clients globally, ensuring that every project is delivered with the highest quality standards. My workflow emphasizes clean code, security best practices, and agile methodologies. Let's create something amazing!
                </p>
            </div>
        </div>
    </section>
"""

services_content = """
    <section class="section" id="services" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align: center;" data-aos="fade-up">
                <h2 class="section-title">What I Do</h2>
                <p class="section-subtitle">I offer a wide range of web development services to help you establish a strong digital presence.</p>
            </div>
            
            <div class="services-grid">
                <div class="service-card" data-aos="zoom-in" data-aos-delay="100">
                    <div class="card-glow"></div>
                    <h3>WordPress Solutions</h3>
                    <p>Custom theme and plugin development, Headless WP architecture, and E-commerce integrations tailored for your specific needs.</p>
                </div>
                
                <div class="service-card" data-aos="zoom-in" data-aos-delay="200">
                    <div class="card-glow"></div>
                    <h3>Frontend Development</h3>
                    <p>Building responsive, high-performance web applications using modern technologies like React, Vue, and Tailwind CSS.</p>
                </div>

                <div class="service-card" data-aos="zoom-in" data-aos-delay="300">
                    <div class="card-glow"></div>
                    <h3>Backend Architecture</h3>
                    <p>Creating robust APIs and backend systems using Node.js, PHP, and modern database solutions to power complex applications.</p>
                </div>

                <div class="service-card" data-aos="zoom-in" data-aos-delay="400">
                    <div class="card-glow"></div>
                    <h3>UI/UX Implementation</h3>
                    <p>Translating Figma designs into pixel-perfect, interactive, and accessible user interfaces that provide a premium experience.</p>
                </div>
                
                <div class="service-card" data-aos="zoom-in" data-aos-delay="500">
                    <div class="card-glow"></div>
                    <h3>SEO Optimization</h3>
                    <p>Ensuring your website ranks high on Google by following best on-page SEO practices and optimizing loading speeds.</p>
                </div>
                
                <div class="service-card" data-aos="zoom-in" data-aos-delay="600">
                    <div class="card-glow"></div>
                    <h3>Maintenance & Support</h3>
                    <p>Providing long-term maintenance, security updates, and performance monitoring to keep your site running flawlessly.</p>
                </div>
            </div>
        </div>
    </section>
"""

skills_content = """
    <section class="section" id="skills">
        <div class="container">
            <div data-aos="fade-up">
                <h2 class="section-title">Skills</h2>
                <p class="section-subtitle">These are the technologies I've worked with</p>
            </div>

            <div class="skills-grid">
                <div class="skill-card wordpress" data-aos="flip-left" data-aos-delay="100">
                    <div class="icon"><i class="fab fa-wordpress"></i></div>
                    <h4>WordPress</h4>
                </div>
                
                <div class="skill-card javascript" data-aos="flip-left" data-aos-delay="200">
                    <div class="icon"><i class="fab fa-js"></i></div>
                    <h4>JavaScript</h4>
                </div>

                <div class="skill-card react" data-aos="flip-left" data-aos-delay="300">
                    <div class="icon"><i class="fab fa-react"></i></div>
                    <h4>React.js</h4>
                </div>

                <div class="skill-card php" data-aos="flip-left" data-aos-delay="400">
                    <div class="icon"><i class="fab fa-php"></i></div>
                    <h4>PHP</h4>
                </div>

                <div class="skill-card html" data-aos="flip-left" data-aos-delay="500">
                    <div class="icon"><i class="fab fa-html5"></i></div>
                    <h4>HTML5</h4>
                </div>

                <div class="skill-card css" data-aos="flip-left" data-aos-delay="600">
                    <div class="icon"><i class="fab fa-sass"></i></div>
                    <h4>CSS3/SCSS</h4>
                </div>
                
                <div class="skill-card javascript" data-aos="flip-left" data-aos-delay="700">
                    <div class="icon"><i class="fab fa-node-js"></i></div>
                    <h4>Node.js</h4>
                </div>
                
                <div class="skill-card css" data-aos="flip-left" data-aos-delay="800">
                    <div class="icon"><i class="fab fa-css3-alt"></i></div>
                    <h4>Tailwind</h4>
                </div>
                
                <div class="skill-card php" data-aos="flip-left" data-aos-delay="900">
                    <div class="icon"><i class="fas fa-database"></i></div>
                    <h4>MySQL</h4>
                </div>
            </div>
        </div>
    </section>
"""

projects_content = """
    <section class="section" id="projects" style="background: rgba(15, 23, 42, 0.5);">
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
                        <p>A blazing fast custom WordPress architecture optimized for B2B conversions.</p>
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
                        <p>Full-stack WooCommerce integration with custom payment gateways and advanced inventory syncing.</p>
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
                        <p>Advanced property search, dynamic custom post types mapping, and Google Maps integration.</p>
                        <div class="project-btns">
                            <button>Demo</button>
                            <button>Code</button>
                        </div>
                    </div>
                </div>
                
                <div class="project-card" data-aos="zoom-in-up" data-aos-delay="400">
                    <div class="project-img"></div>
                    <div class="project-info">
                        <h3>LMS Learning Management</h3>
                        <p>Custom built courses management system using LearnDash with heavily customized user dashboard.</p>
                        <div class="project-btns">
                            <button>Demo</button>
                            <button>Code</button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

blog_content = """
    <section class="section" id="blog">
        <div class="container">
            <div data-aos="fade-up">
                <h2 class="section-title">Latest Blog</h2>
                <p class="section-subtitle">Insights, thoughts, and tutorials on web development</p>
            </div>

            <div class="blog-grid">
                <div class="blog-card" data-aos="fade-up" data-aos-delay="100">
                    <div class="blog-img">
                        <span class="date">Oct 12, 2026</span>
                    </div>
                    <div class="blog-content">
                        <span class="category">WordPress</span>
                        <h3><a href="#">Building Headless WordPress Sites in 2026</a></h3>
                        <p>Discover the latest techniques to decouple your WordPress backend from the frontend using React and Next.js...</p>
                        <a href="#" class="read-more">Read More →</a>
                    </div>
                </div>
                
                <div class="blog-card" data-aos="fade-up" data-aos-delay="200">
                    <div class="blog-img">
                        <span class="date">Sep 28, 2026</span>
                    </div>
                    <div class="blog-content">
                        <span class="category">Frontend</span>
                        <h3><a href="#">Mastering CSS Grid and Flexbox</a></h3>
                        <p>A comprehensive guide to creating complex, responsive layouts with minimal code using modern CSS features...</p>
                        <a href="#" class="read-more">Read More →</a>
                    </div>
                </div>
                
                <div class="blog-card" data-aos="fade-up" data-aos-delay="300">
                    <div class="blog-img">
                        <span class="date">Sep 15, 2026</span>
                    </div>
                    <div class="blog-content">
                        <span class="category">Backend</span>
                        <h3><a href="#">Securing Your PHP Applications</a></h3>
                        <p>Learn the top 10 vulnerabilities in PHP development and exactly how you can patch them in your next project...</p>
                        <a href="#" class="read-more">Read More →</a>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

testimonials_content = """
    <section class="section" id="testimonials" style="position: relative; overflow: hidden; background: rgba(15, 23, 42, 0.5);">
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
                
                <div class="service-card" data-aos="fade-up" data-aos-delay="300" style="padding: 30px;">
                    <div style="color: var(--accent); font-size: 4rem; position: absolute; top: 10px; left: 20px; opacity: 0.2; font-family: serif;">"</div>
                    <p style="margin-top: 20px; margin-bottom: 30px; font-style: italic;">Piash delivered the project ahead of schedule and the code quality was top notch. We will definitely hire him again for future work.</p>
                    <div style="display: flex; align-items: center; gap: 15px;">
                        <div style="width: 50px; height: 50px; border-radius: 50%; background: linear-gradient(to right, var(--primary), var(--accent)); display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 1.2rem;">E</div>
                        <div>
                            <h4 style="font-weight: bold;">Emily Roberts</h4>
                            <p style="color: var(--primary); font-size: 0.9rem;">Director, Kreative Agency</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </section>
"""

contact_content = """
    <section class="section" id="contact">
        <div class="container">
            <div data-aos="fade-up" style="text-align: center;">
                <h2 class="section-title">Contact Us</h2>
                <p class="section-subtitle">Submit the form below to get in touch with me</p>
            </div>

            <div data-aos="fade-up" data-aos-delay="100">
                <form action="#" method="POST" class="contact-form">
                    <div class="form-row">
                        <input type="text" name="first_name" placeholder="First Name" required>
                        <input type="text" name="last_name" placeholder="Last Name" required>
                    </div>
                    <div class="form-row">
                        <input type="email" name="email" placeholder="Email Address" required>
                        <input type="tel" name="phone" placeholder="Phone Number" required>
                    </div>
                    <input type="text" name="subject" placeholder="Subject" required>
                    <textarea name="message" placeholder="Your Message" rows="8" required></textarea>
                    <button type="submit" class="btn-primary">Send Us <i class="fas fa-paper-plane" style="margin-left: 10px;"></i></button>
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

# Write files
for filename, content in pages.items():
    page_header = header.replace(f'href="{filename}"', f'href="{filename}" class="active"')
    with open(filename, "w") as f:
        f.write(page_header + content + footer)
    print(f"Generated {filename}")
