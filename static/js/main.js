/*
 * main.js — front-end interactions for the portfolio site.
 *
 * Vanilla JS, no framework. Features:
 *   - Dark / light theme toggle with localStorage persistence.
 *   - Accessible mobile navigation drawer.
 *   - Scroll-reveal animations via IntersectionObserver.
 *   - Active-section highlighting in the navbar.
 *   - Reading-progress bar + back-to-top button.
 *   - A tiny "typewriter" effect for the hero role text.
 *
 * The theme is applied as early as possible by an inline script in <head>
 * (to avoid a flash); this file only wires up the toggle and the rest.
 */
(function () {
    "use strict";

    /* ---------------------------------------------------------------- */
    /* Theme toggle                                                      */
    /* ---------------------------------------------------------------- */
    const root = document.documentElement;

    function currentTheme() {
        return root.classList.contains("dark") ? "dark" : "light";
    }

    function applyTheme(theme) {
        root.classList.toggle("dark", theme === "dark");
        try {
            localStorage.setItem("theme", theme);
        } catch (e) {
            /* storage may be unavailable (private mode); ignore. */
        }
        document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
            btn.setAttribute("aria-pressed", String(theme === "dark"));
            const sun = btn.querySelector("[data-icon-sun]");
            const moon = btn.querySelector("[data-icon-moon]");
            if (sun && moon) {
                sun.classList.toggle("hidden", theme !== "dark");
                moon.classList.toggle("hidden", theme === "dark");
            }
        });
    }

    // Sync toggle button state on load.
    applyTheme(currentTheme());

    document.querySelectorAll("[data-theme-toggle]").forEach(function (btn) {
        btn.addEventListener("click", function () {
            applyTheme(currentTheme() === "dark" ? "light" : "dark");
        });
    });

    /* ---------------------------------------------------------------- */
    /* Mobile navigation drawer                                          */
    /* ---------------------------------------------------------------- */
    const menuBtn = document.querySelector("[data-menu-toggle]");
    const mobileMenu = document.querySelector("[data-mobile-menu]");

    function closeMenu() {
        if (!mobileMenu || !menuBtn) return;
        mobileMenu.classList.add("hidden");
        menuBtn.setAttribute("aria-expanded", "false");
    }

    if (menuBtn && mobileMenu) {
        menuBtn.addEventListener("click", function () {
            const isHidden = mobileMenu.classList.toggle("hidden");
            menuBtn.setAttribute("aria-expanded", String(!isHidden));
        });
        // Close after selecting a link or pressing Escape.
        mobileMenu.querySelectorAll("a").forEach(function (link) {
            link.addEventListener("click", closeMenu);
        });
        document.addEventListener("keydown", function (e) {
            if (e.key === "Escape") closeMenu();
        });
    }

    /* ---------------------------------------------------------------- */
    /* Navbar shadow on scroll                                           */
    /* ---------------------------------------------------------------- */
    const header = document.querySelector("[data-navbar]");

    /* ---------------------------------------------------------------- */
    /* Scroll-reveal                                                     */
    /* ---------------------------------------------------------------- */
    const revealEls = document.querySelectorAll("[data-reveal], [data-reveal-group]");
    if ("IntersectionObserver" in window && revealEls.length) {
        const io = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        io.unobserve(entry.target);
                    }
                });
            },
            { threshold: 0.15 }
        );
        revealEls.forEach(function (el) {
            io.observe(el);
        });
    } else {
        // No observer support: just show everything.
        revealEls.forEach(function (el) {
            el.classList.add("is-visible");
        });
    }

    /* ---------------------------------------------------------------- */
    /* Active-section highlight                                          */
    /* ---------------------------------------------------------------- */
    const sections = Array.prototype.slice.call(
        document.querySelectorAll("section[id]")
    );
    const navLinks = Array.prototype.slice.call(
        document.querySelectorAll("[data-nav-link]")
    );

    function setActiveLink(id) {
        navLinks.forEach(function (link) {
            const isActive = link.getAttribute("href") === "#" + id;
            link.classList.toggle("active", isActive);
        });
    }

    if (sections.length && navLinks.length && "IntersectionObserver" in window) {
        const spy = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        setActiveLink(entry.target.id);
                    }
                });
            },
            { rootMargin: "-45% 0px -50% 0px" }
        );
        sections.forEach(function (section) {
            spy.observe(section);
        });
    }

    /* ---------------------------------------------------------------- */
    /* Scroll progress bar + back-to-top + navbar shadow                */
    /* ---------------------------------------------------------------- */
    const progress = document.getElementById("scroll-progress");
    const toTop = document.getElementById("back-to-top");

    function onScroll() {
        const scrollTop = window.scrollY || document.documentElement.scrollTop;
        const docHeight =
            document.documentElement.scrollHeight - window.innerHeight;
        const pct = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;

        if (progress) progress.style.width = pct + "%";
        if (toTop) toTop.classList.toggle("show", scrollTop > 400);
        if (header) header.classList.toggle("shadow-lg", scrollTop > 8);
    }

    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();

    if (toTop) {
        toTop.addEventListener("click", function () {
            window.scrollTo({ top: 0, behavior: "smooth" });
        });
    }

    /* ---------------------------------------------------------------- */
    /* Hero typewriter                                                   */
    /* ---------------------------------------------------------------- */
    const typeEl = document.querySelector("[data-typewriter]");
    if (typeEl) {
        let phrases;
        try {
            phrases = JSON.parse(typeEl.getAttribute("data-typewriter"));
        } catch (e) {
            phrases = [];
        }
        const reduceMotion = window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        ).matches;

        if (Array.isArray(phrases) && phrases.length && !reduceMotion) {
            let pi = 0;
            let ci = 0;
            let deleting = false;

            const tick = function () {
                const phrase = phrases[pi];
                typeEl.textContent = phrase.substring(0, ci);

                if (!deleting && ci < phrase.length) {
                    ci++;
                    setTimeout(tick, 75);
                } else if (deleting && ci > 0) {
                    ci--;
                    setTimeout(tick, 40);
                } else if (!deleting && ci === phrase.length) {
                    deleting = true;
                    setTimeout(tick, 1600);
                } else {
                    deleting = false;
                    pi = (pi + 1) % phrases.length;
                    setTimeout(tick, 300);
                }
            };
            tick();
        } else if (Array.isArray(phrases) && phrases.length) {
            typeEl.textContent = phrases[0];
        }
    }

    /* ---------------------------------------------------------------- */
    /* Footer year                                                       */
    /* ---------------------------------------------------------------- */
    const yearEl = document.getElementById("year");
    if (yearEl) yearEl.textContent = String(new Date().getFullYear());

    /* ---------------------------------------------------------------- */
    /* Re-run reveal wiring after HTMX swaps (contact form)             */
    /* ---------------------------------------------------------------- */
    document.body.addEventListener("htmx:afterSwap", function () {
        document
            .querySelectorAll("[data-reveal], [data-reveal-group]")
            .forEach(function (el) {
                el.classList.add("is-visible");
            });
    });
})();
