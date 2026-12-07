/* ==========================================================================
   GSAP 3 + ScrollTrigger Motion Choreography
   - Respects prefers-reduced-motion via gsap.matchMedia()
   - Never hides content via CSS opacity: 0 (offline/no-JS safe)
   ========================================================================== */

(function () {
  "use strict";

  function initMotion() {
    if (!window.gsap) return;
    const gsap = window.gsap;
    const hasST = Boolean(window.ScrollTrigger);
    if (hasST) {
      gsap.registerPlugin(ScrollTrigger);
    }

    const mm = gsap.matchMedia();

    mm.add(
      {
        allowMotion: "(prefers-reduced-motion: no-preference)",
        isDesktop: "(min-width: 900px)",
      },
      (context) => {
        const { allowMotion, isDesktop } = context.conditions;
        if (!allowMotion) return;

        // Subtle backdrop depth parallax on desktop
        if (hasST && isDesktop && document.querySelector(".codex-backdrop")) {
          gsap.to(".codex-backdrop", {
            y: -28,
            ease: "none",
            scrollTrigger: {
              trigger: document.body,
              start: "top top",
              end: "bottom bottom",
              scrub: 1,
            },
          });
        }

        // Index Page Animations
        if (document.querySelector(".hero-banner")) {
          const introTl = gsap.timeline({
            defaults: { duration: 0.55, ease: "power3.out" },
          });

          introTl
            .from(".hero-banner", { y: 18, autoAlpha: 0 })
            .from(".stat-pill", { y: 12, autoAlpha: 0, stagger: 0.08 }, "-=0.3")
            .from(".filter-panel", { y: 12, autoAlpha: 0 }, "-=0.25");

          if (hasST) {
            ScrollTrigger.batch(".hero-card", {
              interval: 0.08,
              batchMax: 12,
              start: "top 92%",
              once: true,
              onEnter: (batch) => {
                gsap.from(batch, {
                  y: 22,
                  autoAlpha: 0,
                  duration: 0.45,
                  ease: "power2.out",
                  stagger: 0.035,
                  clearProps: "transform,opacity,visibility",
                });
              },
            });
          }

          // Smooth hover elevation on cards
          document.querySelectorAll(".hero-card").forEach((card) => {
            card.addEventListener("mouseenter", () => {
              gsap.to(card, { y: -5, duration: 0.2, ease: "power2.out", overwrite: "auto" });
            });
            card.addEventListener("mouseleave", () => {
              gsap.to(card, { y: 0, duration: 0.25, ease: "power2.out", overwrite: "auto" });
            });
          });
        }

        // Character Dossier Page Animations
        if (document.querySelector(".char-header")) {
          const dossierTl = gsap.timeline({
            defaults: { duration: 0.5, ease: "power3.out" },
          });

          dossierTl
            .from(".portrait-frame", { x: -20, autoAlpha: 0, clearProps: "transform" })
            .from(".char-header", { y: 16, autoAlpha: 0, clearProps: "transform" }, "<0.08")
            .from(".char-header-badges .chip", { scale: 0.9, autoAlpha: 0, stagger: 0.05 }, "-=0.25");

          if (hasST) {
            document.querySelectorAll(".section-panel").forEach((panel) => {
              gsap.from(panel, {
                y: 20,
                autoAlpha: 0,
                duration: 0.5,
                ease: "power2.out",
                clearProps: "transform,opacity,visibility",
                scrollTrigger: {
                  trigger: panel,
                  start: "top 88%",
                  once: true,
                },
              });
            });

            if (document.querySelector(".dh-feature")) {
              gsap.from(".dh-feature", {
                x: -10,
                autoAlpha: 0,
                duration: 0.35,
                stagger: 0.06,
                ease: "power2.out",
                clearProps: "transform,opacity,visibility",
                scrollTrigger: {
                  trigger: ".dh-card",
                  start: "top 82%",
                  once: true,
                },
              });
            }
          }
        }
      }
    );

    window.addEventListener("load", () => {
      if (hasST) ScrollTrigger.refresh();
    });
  }

  window.CodexMotion = {
    refreshScroll: function () {
      if (window.ScrollTrigger) window.ScrollTrigger.refresh();
    },
    pulseCards: function (cards) {
      if (!window.gsap || !cards.length) return;
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      window.gsap.fromTo(
        cards,
        { y: 10, autoAlpha: 0.35 },
        {
          y: 0,
          autoAlpha: 1,
          duration: 0.28,
          stagger: 0.015,
          ease: "power2.out",
          overwrite: "auto",
          clearProps: "transform,opacity,visibility",
        }
      );
    },
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initMotion);
  } else {
    initMotion();
  }
})();
