import os

# V10 Incorporating Swiper styles & script tags
header = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>MS Sohan Islam Piash | Portfolio</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <link href="https://unpkg.com/aos@2.3.1/dist/aos.css" rel="stylesheet">
    <!-- Swiper Slider CSS -->
    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swiper@10/swiper-bundle.min.css" />
    <link rel="stylesheet" href="./assets/css/style.css">
</head>
<body>
    <header class="header">
        <div class="container nav-container">
            <div class="logo" data-aos="fade-down"><a href="index.html">Piash<span>.</span></a></div>
            <ul class="nav-menu" id="nav-menu">
                <li><a href="index.html">Home</a></li>
                <li><a href="about.html">About</a></li>
                <li><a href="services.html">Services</a></li>
                <li><a href="skills.html">Skills</a></li>
                <li><a href="projects.html">Projects</a></li>
                <li><a href="blog.html">Blog</a></li>
                <li><a href="testimonials.html">Reviews</a></li>
                <li><a href="contact.html">Contact</a></li>
            </ul>
            <button class="mobile-toggle" id="mobile-toggle"><i class="fas fa-bars"></i></button>
        </div>
    </header>
"""

footer = """
    <footer class="footer">
        <div class="footer-cta-container">
            <div class="footer-cta" data-aos="zoom-in">
                <div class="cta-text"><h2>Ready to build your next project?</h2><p>Collaborate for digital precision.</p></div>
                <div class="cta-btn"><a href="contact.html" class="btn-primary">Contact Me</a></div>
            </div>
        </div>
        <div class="container footer-main">
            <div class="footer-brand"><div class="logo">Piash<span>.</span></div><p>Full-Stack Architect creating modern web flows.</p></div>
            <div class="footer-links-group">
                <div class="footer-links"><h4>Explore</h4><ul><li><a href="index.html">Home</a></li><li><a href="projects.html">Work</a></li></ul></div>
                <div class="footer-links"><h4>Utility</h4><ul><li><a href="contact.html">Mail</a></li></ul></div>
            </div>
        </div>
        <div class="footer-bottom"><div class="container"><p>&copy; 2026 MS Sohan Islam Piash.</p></div></div>
    </footer>
    
    <!-- Core Global Scripts -->
    <script src="https://unpkg.com/aos@2.3.1/dist/aos.js"></script>
    <!-- Swiper Core Script -->
    <script src="https://cdn.jsdelivr.net/npm/swiper@10/swiper-bundle.min.js"></script>
    <script>
        AOS.init({duration: 800, once: true, offset: 50});
        
        // Mobile Toggle
        const toggleBtn = document.getElementById('mobile-toggle');
        const navMenu = document.getElementById('nav-menu');
        toggleBtn.addEventListener('click', () => {
            navMenu.classList.toggle('active');
            toggleBtn.querySelector('i').classList.toggle('fa-times');
            toggleBtn.querySelector('i').classList.toggle('fa-bars');
        });

        // Swiper Testimonial initialization (FORCED 1 VIEW ONLY centering as requested)
        const swiper = new Swiper('.testimonial-swiper', {
            slidesPerView: 1,
            spaceBetween: 30,
            loop: true,
            grabCursor: true,
            centeredSlides: true,
            autoplay: {
                delay: 5000,
                disableOnInteraction: false,
            },
            pagination: {
                el: '.swiper-pagination',
                clickable: true,
                dynamicBullets: true,
            },
            navigation: {
                nextEl: '.swiper-button-next',
                prevEl: '.swiper-button-prev',
            },
        });
    </script>
</body>
</html>"""

hero_content = """
    <section class="hero section">
        <div class="glow-1"></div><div class="glow-2"></div>
        <div class="container hero-content">
            <div class="hero-text" data-aos="fade-right">
                <span class="subtitle">WELCOME TO MY UNIVERSE</span>
                <h1>I'm a <span class="text-gradient">Full-Stack</span><div class="hero-text-roller"><div class="roller-track"><span>WordPress</span><span>Frontend</span><span>Backend</span><span>React.js</span><span>WordPress</span></div></div>Developer</h1>
                <p>Hi, I am MS Sohan Islam Piash. Crafting premium performance modern digital pipelines.</p>
                <div class="hero-btns"><a href="projects.html" class="btn-primary">View Work</a></div>
            </div>
            <div class="hero-image"><div class="img-box"><img src="profile.jpg" alt="Photo"></div></div>
        </div>
    </section>
"""

about_content = """
    <section class="section" id="about">
        <div class="container">
            <div class="about-grid">
                <div class="about-content">
                    <h2 class="section-title">About Me</h2>
                    <p>Expert bespoke systems deployment architect. Translating rigid legacy constructs into decoupled modern environments.</p>
                    <div class="about-stats"><div class="stat-item"><h3>5+</h3><p>Years</p></div></div>
                </div>
                <div class="about-image-container"><img src="about-img.png" alt="Me" class="about-img"></div>
            </div>
        </div>
    </section>
"""

services_content = """
    <section class="section" id="services" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align:center; margin-bottom: 40px;"><h2 class="section-title">Execution Logic</h2></div>
            <div class="services-grid">
                <div class="service-card"><h3>WP Solutions</h3><p>Optimized themes build.</p></div>
                <div class="service-card"><h3>Node Apps</h3><p>Scalable backend layers.</p></div>
                <div class="service-card"><h3>UX Engineering</h3><p>Visual fidelity control.</p></div>
            </div>
        </div>
    </section>
"""

skills_content = """
    <section class="section" id="skills">
        <div class="container">
            <div style="text-align:center;"><h2 class="section-title">Core Arsenal</h2></div>
            <div class="skills-grid">
                <div class="skill-card wordpress"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-wordpress"></i></div><h4>WordPress</h4></div><div class="header-right"><span class="skill-percentage">95%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 95%;"></div></div></div>
                <div class="skill-card react"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-react"></i></div><h4>React.js</h4></div><div class="header-right"><span class="skill-percentage">88%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 88%;"></div></div></div>
                <div class="skill-card db"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fas fa-database"></i></div><h4>MySQL DB</h4></div><div class="header-right"><span class="skill-percentage">85%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 85%;"></div></div></div>
                <div class="skill-card node"><div class="skill-card-header"><div class="header-left"><div class="icon"><i class="fab fa-node-js"></i></div><h4>Node.js</h4></div><div class="header-right"><span class="skill-percentage">82%</span></div></div><div class="progress-bar-container"><div class="progress-bar-fill" style="--target-width: 82%;"></div></div></div>
            </div>
        </div>
    </section>
"""

projects_content = """
    <section class="section" id="projects" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align:center;"><h2 class="section-title">Live Deployments</h2></div>
            <div class="projects-grid">
                <div class="project-card"><div class="project-img"></div><div class="project-info"><h3>Ecom Core</h3><p>Scaled logic.</p></div></div>
                <div class="project-card"><div class="project-img"></div><div class="project-info"><h3>SaaS Node</h3><p>Live mesh.</p></div></div>
            </div>
        </div>
    </section>
"""

blog_content = """
    <section class="section" id="blog">
        <div class="container">
            <div style="text-align:center;"><h2 class="section-title">Articles</h2></div>
            <div class="blog-grid">
                <div class="blog-card"><div class="blog-img"></div><div class="blog-content"><h3>Optimization</h3><p>Read more</p></div></div>
            </div>
        </div>
    </section>
"""

# EXTENDED TESTIMONIAL REWRITE FEATURING SWIPER WRAPPERS AND THE 1-SLIDER CENTERED VIEW REQUEST
testimonials_content = """
    <section class="testimonials-section" id="testimonials" style="background: rgba(15, 23, 42, 0.5);">
        <div class="container">
            <div style="text-align: center; margin-bottom: 50px;" data-aos="fade-up">
                <h2 class="section-title">Success Stories</h2>
                <p class="section-subtitle" style="margin-inline:auto;">Verbatim verification from high-level institutional partners and satisfied deployment clients.</p>
            </div>
            
            <!-- Main Swiper Carousel Wrapper -->
            <div class="reviews-container" data-aos="zoom-in">
                <div class="swiper testimonial-swiper">
                    <div class="swiper-wrapper">
                        
                        <!-- Slide 1 -->
                        <div class="swiper-slide">
                            <div class="testimonial-slide">
                                <div class="quote-icon-large"><i class="fas fa-quote-right"></i></div>
                                <div class="rating-stars">
                                    <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i>
                                </div>
                                <p class="testimonial-content">
                                    "Working with Sohan was absolutely seamless. He converted our legacy architecture into a bleeding-edge modern Next/WP headless hybrid setup that cut load latency by over 75% and immediately boosted conversions."
                                </p>
                                <div class="client-meta">
                                    <div class="client-avatar">SJ</div>
                                    <div class="client-info">
                                        <h4>Sarah Jenkins</h4>
                                        <p>Chief Operations, TechNova</p>
                                    </div>
                                </div>
                            </div>
                        </div>
                        
                        <!-- Slide 2 -->
                        <div class="swiper-slide">
                            <div class="testimonial-slide">
                                <div class="quote-icon-large"><i class="fas fa-quote-right"></i></div>
                                <div class="rating-stars">
                                    <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i>
                                </div>
                                <p class="testimonial-content">
                                    "The technical rigor Piash employs is completely distinct. From initial systems diagramming to final integration testing, the workflow was robust, and deliverables exceeded every operational KPI established."
                                </p>
                                <div class="client-meta">
                                    <div class="client-avatar">MC</div>
                                    <div class="client-info">
                                        <h4>Michael Chen</h4>
                                        <p>Engineering VP, Forge Logistics</p>
                                    </div>
                                </div>
                            </div>
                        </div>

                        <!-- Slide 3 -->
                        <div class="swiper-slide">
                            <div class="testimonial-slide">
                                <div class="quote-icon-large"><i class="fas fa-quote-right"></i></div>
                                <div class="rating-stars">
                                    <i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star"></i><i class="fas fa-star-half-alt"></i>
                                </div>
                                <p class="testimonial-content">
                                    "Remarkable visual execution combined with rigid, reliable backend engineering logic. Piash delivers precisely what enterprise-tier clients demand: zero downtime, clean documentation, and speed."
                                </p>
                                <div class="client-meta">
                                    <div class="client-avatar">ER</div>
                                    <div class="client-info">
                                        <h4>Emily Richards</h4>
                                        <p>Director, Global Creatives</p>
                                    </div>
                                </div>
                            </div>
                        </div>

                    </div> <!-- End Wrapper -->
                    
                    <!-- Navigation and Pagination controls provided by Swiper -->
                    <div class="swiper-pagination"></div>
                    <div class="swiper-button-next"></div>
                    <div class="swiper-button-prev"></div>
                    
                </div> <!-- End Swiper -->
            </div> <!-- End Reviews Container -->
        </div>
    </section>
"""

contact_content = """
    <section class="section" id="contact">
        <div class="container">
            <div class="contact-grid" data-aos="fade-up">
                <div class="contact-form-wrapper"><form class="contact-form"><input type="text" placeholder="Name"><button type="submit">Submit</button></form></div>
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
    print(f"V10SwiperComplete {filename}")
