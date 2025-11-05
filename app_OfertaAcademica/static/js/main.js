// JavaScript personalizado para el sistema de oferta académica

document.addEventListener('DOMContentLoaded', function() {
    // Inicializar tooltips de Bootstrap
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    const tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Inicializar popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    const popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Efecto de carga suave para las tarjetas
    const cards = document.querySelectorAll('.card-hover');
    cards.forEach((card, index) => {
        card.style.animationDelay = `${index * 0.1}s`;
        card.classList.add('fade-in');
    });

    // Validación de formularios
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const requiredFields = form.querySelectorAll('[required]');
            let valid = true;

            requiredFields.forEach(field => {
                if (!field.value.trim()) {
                    valid = false;
                    field.classList.add('is-invalid');
                } else {
                    field.classList.remove('is-invalid');
                    field.classList.add('is-valid');
                }
            });

            if (!valid) {
                e.preventDefault();
                showAlert('Por favor, completa todos los campos requeridos.', 'danger');
            }
        });
    });

    // Función para mostrar alertas
    window.showAlert = function(message, type = 'info') {
        const alertDiv = document.createElement('div');
        alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
        alertDiv.innerHTML = `
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
        `;
        
        const container = document.querySelector('.container') || document.body;
        container.insertBefore(alertDiv, container.firstChild);

        // Auto-eliminar después de 5 segundos
        setTimeout(() => {
            if (alertDiv.parentNode) {
                alertDiv.remove();
            }
        }, 5000);
    };

    // Filtro para carreras
    const setupCarreraFilters = () => {
        const filterButtons = document.querySelectorAll('.filter-btn');
        const carreraCards = document.querySelectorAll('.carrera-card');

        filterButtons.forEach(button => {
            button.addEventListener('click', function() {
                const filter = this.getAttribute('data-filter');
                
                // Actualizar botón activo
                filterButtons.forEach(btn => btn.classList.remove('active'));
                this.classList.add('active');

                // Filtrar carreras
                carreraCards.forEach(card => {
                    if (filter === 'all' || card.getAttribute('data-area') === filter) {
                        card.style.display = 'block';
                        card.classList.add('fade-in');
                    } else {
                        card.style.display = 'none';
                        card.classList.remove('fade-in');
                    }
                });
            });
        });
    };

    // Contador de carreras por área
    const updateCarreraCounts = () => {
        const areas = ['administrativa', 'tecnologica', 'salud', 'quimica'];
        areas.forEach(area => {
            const count = document.querySelectorAll(`[data-area="${area}"]`).length;
            const badge = document.querySelector(`.count-${area}`);
            if (badge) {
                badge.textContent = count;
            }
        });
    };

    // Inicializar funciones
    setupCarreraFilters();
    updateCarreraCounts();

    // Smooth scroll para enlaces internos
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Cargar dinámicamente los planes de estudio
    window.loadPlanEstudio = function(carreraId) {
        const button = document.querySelector(`.btn-plan-${carreraId}`);
        if (button) {
            button.innerHTML = '<span class="loading-spinner"></span> Cargando...';
            button.disabled = true;
            
            // Simular carga (en producción sería una petición real)
            setTimeout(() => {
                button.innerHTML = '<i class="fas fa-download"></i> Descargar Plan';
                button.disabled = false;
            }, 1500);
        }
    };

    console.log('Sistema de Oferta Académica CBTIS 128 - Cargado correctamente');
});