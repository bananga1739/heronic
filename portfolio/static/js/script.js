document.addEventListener('DOMContentLoaded', () => {
    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    // Flash message auto-hide
    const flashes = document.querySelectorAll('.flash');
    if (flashes.length) {
        setTimeout(() => {
            flashes.forEach(f => f.style.opacity = '0');
            setTimeout(() => flashes.forEach(f => f.remove()), 500);
        }, 4000);
    }
});