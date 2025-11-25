// API Configuration
const API_URL = 'http://localhost:5000';

// Estado de la aplicación
let chatsData = [];
let currentFilter = 'all';
let currentType = 'empresa_afiliada'; // 'empresa_afiliada' o 'cliente'
let selectedChat = null;
let oportunidadesData = [];
let currentView = 'chats';

// Función de utilidad para hacer peticiones al backend
async function fetchAPI(endpoint, options = {}) {
    try {
        const response = await fetch(`${API_URL}${endpoint}`, {
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            },
            ...options
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error en petición API:', error);
        throw error;
    }
}

// Datos de ejemplo de chats de WhatsApp
const sampleChats = [
    {
        id: 1,
        nombre: 'Juan Pérez',
        telefono: '+34 600 111 222',
        categoria: 'nuevo',
        ultimoMensaje: '¿Tienen disponibilidad para mañana?',
        hora: '10:30',
        email: 'juan@example.com',
        empresa: 'Tech Solutions',
        notas: 'Interesado en servicios de consultoría'
    },
    {
        id: 2,
        nombre: 'María García',
        telefono: '+34 611 222 333',
        categoria: 'posible',
        ultimoMensaje: 'Me gustaría conocer más sobre sus productos',
        hora: '09:15',
        email: 'maria@example.com',
        empresa: 'Innovate Corp',
        notas: 'Contacto inicial, pendiente de seguimiento'
    },
    {
        id: 3,
        nombre: 'Carlos Rodríguez',
        telefono: '+34 622 333 444',
        categoria: 'antiguo',
        ultimoMensaje: 'Gracias por el servicio de siempre',
        hora: 'Ayer',
        email: 'carlos@example.com',
        empresa: 'Acme Corp',
        notas: 'Cliente recurrente desde 2023'
    },
    {
        id: 4,
        nombre: 'Ana Martínez',
        telefono: '+34 633 444 555',
        categoria: 'nuevo',
        ultimoMensaje: 'Hola, me recomendaron sus servicios',
        hora: '11:45',
        email: '',
        empresa: '',
        notas: ''
    },
    {
        id: 5,
        nombre: 'Luis Fernández',
        telefono: '+34 644 555 666',
        categoria: 'posible',
        ultimoMensaje: '¿Cuál es el precio del paquete premium?',
        hora: '08:30',
        email: 'luis@example.com',
        empresa: '',
        notas: 'Interesado en plan premium'
    }
];

// Variables para auto-refresh
let lastClientCount = 0;
let autoRefreshInterval = null;

// Inicializar la aplicación
async function init() {
    updateConnectionStatus('connecting');
    await loadClientsFromBackend();
    await loadOportunidadesFromBackend();
    await updateTypeCounts();
    updateChatCounts();
    renderChatList();
    setupEventListeners();
    setupViewSwitching();
    startAutoRefresh(); // Iniciar auto-recarga
    console.log('CRM WhatsApp inicializado');
}

// Auto-refresh cada 10 segundos para detectar nuevos clientes del landing
function startAutoRefresh() {
    // Evitar múltiples intervalos
    if (autoRefreshInterval) {
        clearInterval(autoRefreshInterval);
    }
    
    // Mostrar indicador de auto-refresh
    const indicator = document.getElementById('autoRefreshIndicator');
    if (indicator) {
        indicator.style.display = 'flex';
    }
    
    autoRefreshInterval = setInterval(async () => {
        try {
            // Solo hacer refresh en la vista de chats
            if (currentView === 'chats') {
                await checkForNewClients();
            }
        } catch (error) {
            console.error('Error en auto-refresh:', error);
        }
    }, 10000); // Cada 10 segundos
    
    console.log('🔄 Auto-refresh activado (cada 10 segundos) - Monitoreando nuevos clientes del landing');
}

// Verificar si hay nuevos clientes
async function checkForNewClients() {
    try {
        const clientes = await fetchAPI(`/api/clientes/tipo/${currentType}`);
        
        if (clientes.length > lastClientCount && lastClientCount > 0) {
            const nuevosClientes = clientes.length - lastClientCount;
            showNewClientNotification(nuevosClientes);
            
            // Recargar datos
            await loadClientsFromBackend();
            await updateTypeCounts();
            updateChatCounts();
            renderChatList();
        }
        
        lastClientCount = clientes.length;
    } catch (error) {
        console.error('Error al verificar nuevos clientes:', error);
    }
}

// Mostrar notificación de nuevos clientes
function showNewClientNotification(cantidad) {
    const notification = document.createElement('div');
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 15px 25px;
        border-radius: 12px;
        box-shadow: 0 8px 24px rgba(102, 126, 234, 0.4);
        z-index: 10000;
        animation: slideInRight 0.4s ease-out;
        display: flex;
        align-items: center;
        gap: 12px;
        font-size: 15px;
        font-weight: 500;
        cursor: pointer;
    `;
    notification.innerHTML = `
        <i class="fas fa-bell" style="font-size: 22px; animation: ringBell 0.5s ease-in-out;"></i>
        <div>
            <div style="font-weight: 600;">¡Nuevo${cantidad > 1 ? 's' : ''} cliente${cantidad > 1 ? 's' : ''}!</div>
            <div style="font-size: 13px; opacity: 0.9;">${cantidad} ${cantidad > 1 ? 'empresas se han' : 'empresa se ha'} registrado desde el landing</div>
        </div>
        <i class="fas fa-times" style="margin-left: 10px; cursor: pointer; opacity: 0.7;"></i>
    `;
    
    // Agregar estilos de animación si no existen
    if (!document.getElementById('notificationStyles')) {
        const style = document.createElement('style');
        style.id = 'notificationStyles';
        style.textContent = `
            @keyframes slideInRight {
                from {
                    transform: translateX(400px);
                    opacity: 0;
                }
                to {
                    transform: translateX(0);
                    opacity: 1;
                }
            }
            @keyframes slideOutRight {
                from {
                    transform: translateX(0);
                    opacity: 1;
                }
                to {
                    transform: translateX(400px);
                    opacity: 0;
                }
            }
            @keyframes ringBell {
                0%, 100% { transform: rotate(0deg); }
                25% { transform: rotate(-15deg); }
                75% { transform: rotate(15deg); }
            }
        `;
        document.head.appendChild(style);
    }
    
    document.body.appendChild(notification);
    
    // Cerrar al hacer clic
    notification.addEventListener('click', () => {
        notification.style.animation = 'slideOutRight 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    });
    
    // Auto-cerrar después de 8 segundos
    setTimeout(() => {
        if (notification.parentElement) {
            notification.style.animation = 'slideOutRight 0.3s ease-out';
            setTimeout(() => notification.remove(), 300);
        }
    }, 8000);
    
    // Reproducir sonido (opcional)
    playNotificationSound();
}

// Reproducir sonido de notificación (sutil)
function playNotificationSound() {
    try {
        const audio = new Audio('data:audio/wav;base64,UklGRnoGAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQoGAACBhYqFbF1fdJivrJBhNjVgodDbq2EcBj+a2/LDciUFLIHO8tiJNwgZaLvt559NEAxQp+PwtmMcBjiR1/LMeSwFJHfH8N2QQAoUXrTp66hVFApGn+DyvmwhBTGH0fPTgjMGHm7A7+OZRQ0PVqzn77BdGAg+ltrzxnMpBSx+zPLZiTYHGGS57OihUBELTKXh8bllHAU2jdXzzn0vBSh7yfDdkUIJE1iy5u2rWBQLQ5zd8sNwKAUufMvx2Ig1BxhjuO3ooFARC0mk4PG5ZRwFN47V88+ALwUnecnw3JFCCRNYsuXtqVkVDEGZ2/K+bScFMIPP8dmJNggZZbnt6aFQEQtKpODxuWUcBTeO1fPPgC8FJ3nJ8NyRQgkTWLLl7alZFQxBmdvyvmwnBTCDz/HZiTYIGWW57emiUBELSqTg8bllHAU3jtXzz4AvBSd5yfDckUIJE1iy5e2pWRUMQZnb8r5tJwUwg8/x2Yk2CBlluezpoVARC0qk4PG5ZRwFN47V88+ALwUnecnw3JFCCRNYsuXtqVkVDEGZ2/K+bScFMIPP8dmJNggZZbns6aFQEQtKpODxuWUcBTeO1fPPgC8FJ3nJ8NyRQgkTWLLl7alZFQxBmdvyvmwnBTCDz/HZiTYIGWW57OmhUBELSqTg8bllHAU3jtXzz4AvBSd5yfDckUIJE1iy5e2pWRUMQZnb8r5tJwUwg8/x2Yk2CBlluezpoVARC0qk4PG5ZRwFN47V88+ALwUnecnw3JFCCRNYsuXtqVkVDEGZ2/K+bScFMIPP8dmJNggZZbns6aFQEQtKpODxuWUcBTeO1fPPgC8FJ3nJ8NyRQgkTWLLl7alZFQxBmdvyvm0nBTCDz/HZiTYIGWW57OmhUBELSqTg8bllHAU3jtXzz4AvBSd5yfDckUIJE1iy5e2pWRUMQZnb8r5tJwUwg8/x2Yk2CBlluezpoVARC0qk4PG5ZRwFN47V88+ALwUnecnw3JFCCRNYsuXtqVkVDEGZ2/K+bScFMIPP8dmJNggZZbns6aFQEQtKpODxuWUcBTeO1fPPgC8FJ3nJ8NyRQgkTWLLl7alZFQxBmdvyvm0nBTCDz/HZiTYIGWW57OmhUBELSqTg8bllHAU3jtXzz4AvBSd5yfDckUIJE1iy5e2pWRUMQZnb8r5tJwUwg8/x2Yk2CBlluezpoVARC0qk4PG5ZRwFN47V88+ALwUnecnw3JFCCRNYsuXtqVkVDEGZ2/K+bScFMIPP8dmJNggZZbns6aFQEQtKpODxuWUcBTeO1fPPgC8FJ3nJ8NyRQgkTWLLl7alZFQxBmdvyvm0nBTCDz/HZiTYIGWW57OmhUBELSqTg8bllHAU3jtXzz4AvBSd5yfDckUIJE1iy5e2pWRUMQZnb8r5tJwUwg8/x2Yk2CBlluezo');
        audio.volume = 0.2;
        audio.play().catch(() => {}); // Ignorar errores si el navegador bloquea audio
    } catch (error) {
        // Silenciar errores de audio
    }
}

// Actualizar estado de conexión
function updateConnectionStatus(status) {
    const statusElement = document.getElementById('connectionStatus');
    const dot = statusElement.querySelector('.status-dot');
    const text = statusElement.querySelector('.status-text');
    
    dot.className = 'status-dot';
    
    switch(status) {
        case 'connected':
            dot.classList.add('connected');
            text.textContent = 'Conectado';
            break;
        case 'disconnected':
            dot.classList.add('disconnected');
            text.textContent = 'Sin conexión';
            break;
        case 'connecting':
            text.textContent = 'Conectando...';
            break;
    }
}

// Cargar clientes desde el backend
async function loadClientsFromBackend() {
    try {
        console.log('Intentando conectar con el backend en:', API_URL);
        console.log('Cargando tipo:', currentType);
        const clientes = await fetchAPI(`/api/clientes/tipo/${currentType}`);
        
        console.log('Respuesta del backend:', clientes);
        
        // Convertir clientes del backend a formato de chat
        chatsData = clientes.map(cliente => ({
            id: cliente.id,
            nombre: cliente.nombre,
            telefono: cliente.telefono || 'Sin teléfono',
            categoria: determinarCategoria(cliente),
            tipo: cliente.tipo || 'cliente',
            ultimoMensaje: cliente.notas ? cliente.notas.substring(0, 50) + '...' : 'Sin mensajes',
            hora: formatearFecha(cliente.fecha_registro),
            email: cliente.email || '',
            empresa: cliente.empresa || '',
            notas: cliente.notas || '',
            backendId: cliente.id
        }));

        // Actualizar contador para auto-refresh
        if (lastClientCount === 0) {
            lastClientCount = chatsData.length;
        }

        updateConnectionStatus('connected');
        console.log(`✅ ${chatsData.length} ${currentType === 'empresa_afiliada' ? 'empresas afiliadas' : 'clientes'} cargados desde el backend`);
        
    } catch (error) {
        console.error('❌ Error al cargar clientes del backend:', error);
        updateConnectionStatus('disconnected');
        chatsData = [];
        alert('⚠️ No se pudo conectar con el backend.\n\nAsegúrate de que el servidor esté corriendo en http://localhost:5000\n\nPresiona el botón 🔄 para reintentar.');
    }
}

// Determinar categoría basada en la fecha de registro
function determinarCategoria(cliente) {
    // Si el cliente tiene una nota con categoría explícita, usarla
    if (cliente.notas) {
        if (cliente.notas.toLowerCase().includes('nuevo')) return 'nuevo';
        if (cliente.notas.toLowerCase().includes('posible')) return 'posible';
        if (cliente.notas.toLowerCase().includes('antiguo') || cliente.notas.toLowerCase().includes('recurrente')) return 'antiguo';
    }
    
    // Si no, determinar por fecha de registro
    const fechaRegistro = new Date(cliente.fecha_registro);
    const diasDesdeRegistro = Math.floor((new Date() - fechaRegistro) / (1000 * 60 * 60 * 24));
    
    if (diasDesdeRegistro <= 7) return 'nuevo';
    if (diasDesdeRegistro <= 30) return 'posible';
    return 'antiguo';
}

// Formatear fecha
function formatearFecha(fechaString) {
    if (!fechaString) return 'Hoy';
    
    const fecha = new Date(fechaString);
    const ahora = new Date();
    const diff = ahora - fecha;
    const dias = Math.floor(diff / (1000 * 60 * 60 * 24));
    
    if (dias === 0) {
        const horas = fecha.getHours().toString().padStart(2, '0');
        const minutos = fecha.getMinutes().toString().padStart(2, '0');
        return `${horas}:${minutos}`;
    } else if (dias === 1) {
        return 'Ayer';
    } else if (dias < 7) {
        return `Hace ${dias} días`;
    } else {
        return fecha.toLocaleDateString('es-ES', { day: '2-digit', month: '2-digit' });
    }
}

// Actualizar contadores de categorías
function updateChatCounts() {
    const counts = {
        all: chatsData.length,
        nuevo: chatsData.filter(c => c.categoria === 'nuevo').length,
        posible: chatsData.filter(c => c.categoria === 'posible').length,
        antiguo: chatsData.filter(c => c.categoria === 'antiguo').length
    };

    document.querySelectorAll('.filter-btn[data-filter]').forEach(btn => {
        const filter = btn.dataset.filter;
        const badge = btn.querySelector('.badge');
        if (badge) {
            badge.textContent = counts[filter] || 0;
        }
    });
}

// Actualizar contadores de tipo (empresas afiliadas y clientes)
async function updateTypeCounts() {
    try {
        // Obtener conteos de empresas afiliadas
        const empresas = await fetchAPI('/api/clientes/tipo/empresa_afiliada');
        const clientes = await fetchAPI('/api/clientes/tipo/cliente');
        
        // Actualizar badge de empresas afiliadas
        const empresaBtn = document.querySelector('[data-type="empresa_afiliada"]');
        if (empresaBtn) {
            const badge = empresaBtn.querySelector('.badge');
            if (badge) badge.textContent = empresas.length;
        }
        
        // Actualizar badge de clientes
        const clienteBtn = document.querySelector('[data-type="cliente"]');
        if (clienteBtn) {
            const badge = clienteBtn.querySelector('.badge');
            if (badge) badge.textContent = clientes.length;
        }
    } catch (error) {
        console.error('Error al actualizar contadores de tipo:', error);
    }
}

// Renderizar lista de chats
function renderChatList() {
    const chatList = document.getElementById('chatList');
    const filteredChats = currentFilter === 'all' 
        ? chatsData 
        : chatsData.filter(c => c.categoria === currentFilter);

    if (filteredChats.length === 0) {
        chatList.innerHTML = `
            <div style="padding: 2rem; text-align: center; color: #95a5a6;">
                <p>No hay empresas en esta categoría</p>
            </div>
        `;
        return;
    }

    chatList.innerHTML = filteredChats.map(chat => `
        <div class="chat-item ${selectedChat?.id === chat.id ? 'active' : ''}" data-id="${chat.id}">
            <div class="avatar">${getInitials(chat.nombre)}</div>
            <div class="chat-item-content">
                <div class="chat-item-header">
                    <span class="chat-item-name">${chat.nombre}</span>
                    <span class="chat-item-time">${chat.hora}</span>
                </div>
                <div class="chat-item-message">${chat.ultimoMensaje}</div>
                <span class="chat-item-category category-${chat.categoria}">
                    ${getCategoryLabel(chat.categoria)}
                </span>
            </div>
        </div>
    `).join('');

    // Agregar event listeners a los chats
    chatList.querySelectorAll('.chat-item').forEach(item => {
        item.addEventListener('click', () => {
            const chatId = parseInt(item.dataset.id);
            selectChat(chatId);
        });
    });
}

// Seleccionar un chat
function selectChat(chatId) {
    selectedChat = chatsData.find(c => c.id === chatId);
    
    if (!selectedChat) {
        console.error('No se encontró el chat con ID:', chatId);
        return;
    }

    // Actualizar UI
    document.querySelectorAll('.chat-item').forEach(item => {
        item.classList.toggle('active', parseInt(item.dataset.id) === chatId);
    });

    showChatDetail(selectedChat);
}

// Mostrar detalles del chat
function showChatDetail(chat) {
    console.log('🔵 showChatDetail llamada para:', chat.nombre);
    
    const emptyState = document.querySelector('.empty-state');
    const chatContent = document.getElementById('chatContent');
    
    console.log('📦 Elementos encontrados:', {
        emptyState: emptyState ? 'Sí' : 'No',
        chatContent: chatContent ? 'Sí' : 'No'
    });
    
    // Ocultar el estado vacío
    if (emptyState) {
        emptyState.style.display = 'none';
        console.log('✅ Empty state ocultado');
    }
    
    // Mostrar el contenido del chat con flex
    if (chatContent) {
        chatContent.style.display = 'flex';
        chatContent.style.flexDirection = 'column';
        chatContent.style.flex = '1';
        chatContent.style.width = '100%';
        chatContent.style.height = '100%';
        
        console.log('✅ Chat content mostrado con estilos:', {
            display: chatContent.style.display,
            flexDirection: chatContent.style.flexDirection,
            width: chatContent.style.width,
            height: chatContent.style.height
        });
        
        // Verificar estilos computados
        setTimeout(() => {
            const computed = window.getComputedStyle(chatContent);
            console.log('📊 Estilos computados del chat-content:', {
                display: computed.display,
                width: computed.width,
                height: computed.height,
                flex: computed.flex,
                visibility: computed.visibility,
                opacity: computed.opacity
            });
            
            const rect = chatContent.getBoundingClientRect();
            console.log('📏 Dimensiones del chat-content:', {
                width: rect.width,
                height: rect.height,
                top: rect.top,
                left: rect.left
            });
        }, 100);
    }

    // Actualizar información del header
    const avatarEl = document.getElementById('chatAvatar');
    const nameEl = document.getElementById('chatName');
    const phoneEl = document.getElementById('chatPhone');
    
    if (avatarEl) avatarEl.textContent = getInitials(chat.nombre);
    if (nameEl) nameEl.textContent = chat.nombre;
    if (phoneEl) phoneEl.textContent = chat.telefono;
    
    const statusBadge = document.getElementById('chatStatus');
    if (statusBadge) {
        statusBadge.textContent = getCategoryLabel(chat.categoria);
        statusBadge.className = `status-badge ${chat.categoria}`;
    }

    // Actualizar campos del formulario
    const clientCategory = document.getElementById('clientCategory');
    const clientName = document.getElementById('clientName');
    const clientEmail = document.getElementById('clientEmail');
    const clientCompany = document.getElementById('clientCompany');
    const clientNotes = document.getElementById('clientNotes');
    
    if (clientCategory) clientCategory.value = chat.categoria;
    if (clientName) clientName.value = chat.nombre;
    if (clientEmail) clientEmail.value = chat.email || '';
    if (clientCompany) clientCompany.value = chat.empresa || '';
    if (clientNotes) clientNotes.value = chat.notas || '';
    
    console.log('✅ Detalles del cliente mostrados:', chat.nombre);
}

// Configurar event listeners
function setupEventListeners() {
    // Filtros de tipo (empresa_afiliada / cliente)
    document.querySelectorAll('[data-type]').forEach(btn => {
        btn.addEventListener('click', async () => {
            document.querySelectorAll('[data-type]').forEach(b => {
                b.classList.remove('active');
                b.style.background = '';
                b.style.color = '';
                b.style.border = '';
            });
            btn.classList.add('active');
            btn.style.background = 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)';
            btn.style.color = 'white';
            btn.style.border = 'none';
            
            currentType = btn.dataset.type;
            
            // Limpiar selección al cambiar de tipo
            selectedChat = null;
            document.querySelector('.empty-state').style.display = 'flex';
            document.getElementById('chatContent').style.display = 'none';
            
            // Actualizar título del sidebar
            const sidebarTitle = document.getElementById('sidebarTitle');
            sidebarTitle.textContent = currentType === 'empresa_afiliada' ? 'Empresas Afiliadas' : 'Clientes';
            
            await loadClientsFromBackend();
            await updateTypeCounts();
            updateChatCounts();
            renderChatList();
        });
    });

    // Filtros de estado
    document.querySelectorAll('[data-filter]').forEach(btn => {
        btn.addEventListener('click', () => {
            document.querySelectorAll('[data-filter]').forEach(b => b.classList.remove('active'));
            btn.classList.add('active');
            currentFilter = btn.dataset.filter;
            renderChatList();
        });
    });

    // Cambio de categoría
    document.getElementById('clientCategory').addEventListener('change', (e) => {
        if (selectedChat) {
            selectedChat.categoria = e.target.value;
            const statusBadge = document.getElementById('chatStatus');
            statusBadge.textContent = getCategoryLabel(e.target.value);
            statusBadge.className = `status-badge ${e.target.value}`;
            updateChatCounts();
            renderChatList();
        }
    });

    // Botón guardar
    document.getElementById('btnSave').addEventListener('click', async () => {
        if (!selectedChat) return;

        const clientData = {
            nombre: document.getElementById('clientName').value,
            email: document.getElementById('clientEmail').value,
            telefono: selectedChat.telefono,
            empresa: document.getElementById('clientCompany').value,
            notas: document.getElementById('clientNotes').value
        };

        // Validar email
        if (!clientData.email) {
            alert('El email es obligatorio');
            return;
        }

        try {
            let savedClient;
            
            // Si el cliente tiene backendId, actualizar; si no, crear nuevo
            if (selectedChat.backendId) {
                // Actualizar cliente existente
                savedClient = await fetchAPI(`/api/clientes/${selectedChat.backendId}`, {
                    method: 'PUT',
                    body: JSON.stringify(clientData)
                });
                console.log('Cliente actualizado:', savedClient);
            } else {
                // Crear nuevo cliente
                savedClient = await fetchAPI('/api/clientes', {
                    method: 'POST',
                    body: JSON.stringify(clientData)
                });
                selectedChat.backendId = savedClient.id;
                console.log('Cliente creado:', savedClient);
            }

            // Actualizar datos locales
            Object.assign(selectedChat, clientData);
            selectedChat.categoria = document.getElementById('clientCategory').value;
            
            updateChatCounts();
            renderChatList();
            
            alert('✅ Cliente guardado correctamente en el backend');
        } catch (error) {
            console.error('Error al guardar cliente:', error);
            alert('❌ Error al guardar el cliente. Verifica que el backend esté corriendo.');
        }
    });

    // Botón cancelar
    document.getElementById('btnCancel').addEventListener('click', () => {
        if (selectedChat) {
            showChatDetail(selectedChat);
        }
    });

    // Botón eliminar
    document.getElementById('btnDelete').addEventListener('click', async () => {
        if (!selectedChat) return;
        
        if (!confirm(`¿Estás seguro de que deseas eliminar a ${selectedChat.nombre}?`)) {
            return;
        }

        try {
            // Si el cliente existe en el backend, eliminarlo
            if (selectedChat.backendId) {
                await fetchAPI(`/api/clientes/${selectedChat.backendId}`, {
                    method: 'DELETE'
                });
                console.log('Cliente eliminado del backend');
            }

            // Eliminar del array local
            chatsData = chatsData.filter(chat => chat.id !== selectedChat.id);
            selectedChat = null;

            // Ocultar detalles y actualizar lista
            document.querySelector('.empty-state').style.display = 'flex';
            document.getElementById('chatContent').style.display = 'none';
            
            updateChatCounts();
            renderChatList();
            
            alert('✅ Cliente eliminado correctamente');
        } catch (error) {
            console.error('Error al eliminar cliente:', error);
            alert('❌ Error al eliminar el cliente del backend');
        }
    });

    // Botón nuevo chat
    document.querySelector('.btn-new-chat').addEventListener('click', () => {
        crearNuevoChat();
    });

    // Botón recargar
    document.getElementById('btnRefresh').addEventListener('click', async () => {
        const btn = document.getElementById('btnRefresh');
        btn.disabled = true;
        btn.style.opacity = '0.5';
        
        await loadClientsFromBackend();
        await loadOportunidadesFromBackend();
        await updateTypeCounts();
        updateChatCounts();
        renderChatList();
        
        // Limpiar selección si el cliente ya no existe
        if (selectedChat && !chatsData.find(c => c.id === selectedChat.id)) {
            selectedChat = null;
            document.querySelector('.empty-state').style.display = 'flex';
            document.getElementById('chatContent').style.display = 'none';
        }
        
        btn.disabled = false;
        btn.style.opacity = '1';
        
        console.log('Datos recargados desde el backend');
    });
    
    // Botón nueva oportunidad
    const btnNewOpportunity = document.getElementById('btnNewOpportunity');
    if (btnNewOpportunity) {
        btnNewOpportunity.addEventListener('click', () => {
            crearNuevaOportunidad();
        });
    }
}

// Crear un nuevo chat/cliente
function crearNuevoChat() {
    const nombre = prompt('Nombre del cliente:');
    if (!nombre) return;
    
    const telefono = prompt('Teléfono (ejemplo: +34 600 111 222):');
    if (!telefono) return;
    
    const email = prompt('Email:');
    if (!email) {
        alert('El email es obligatorio');
        return;
    }

    // Crear nuevo chat localmente
    const nuevoChat = {
        id: Date.now(),
        nombre: nombre,
        telefono: telefono,
        categoria: 'nuevo',
        ultimoMensaje: 'Cliente recién agregado',
        hora: 'Ahora',
        email: email,
        empresa: '',
        notas: 'Categoría: Nuevo Cliente'
    };

    chatsData.unshift(nuevoChat);
    updateChatCounts();
    renderChatList();
    selectChat(nuevoChat.id);
    
    alert('✅ Nuevo chat creado. No olvides guardar los datos para sincronizar con el backend.');
}

// Utilidades
function getInitials(name) {
    return name
        .split(' ')
        .map(n => n[0])
        .join('')
        .toUpperCase()
        .substring(0, 2);
}

function getCategoryLabel(category) {
    const labels = {
        nuevo: 'En Proceso',
        posible: 'En Negociación',
        antiguo: 'Afiliado Activo'
    };
    return labels[category] || category;
}

// Cargar oportunidades desde el backend
async function loadOportunidadesFromBackend() {
    try {
        const oportunidades = await fetchAPI('/api/oportunidades');
        oportunidadesData = oportunidades;
        console.log(`✅ ${oportunidadesData.length} oportunidades cargadas desde el backend`);
    } catch (error) {
        console.error('❌ Error al cargar oportunidades:', error);
        oportunidadesData = [];
    }
}

// Configurar cambio de vistas
function setupViewSwitching() {
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            const view = link.dataset.view;
            switchView(view);
        });
    });
}

// Cambiar entre vistas
function switchView(viewName) {
    currentView = viewName;
    
    // Actualizar links activos
    document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
        if (link.dataset.view === viewName) {
            link.classList.add('active');
        }
    });
    
    // Ocultar todas las vistas
    document.querySelectorAll('.view-container').forEach(view => {
        view.classList.remove('active');
    });
    
    // Mostrar vista seleccionada
    switch(viewName) {
        case 'chats':
            document.getElementById('chatsView').classList.add('active');
            break;
        case 'oportunidades':
            document.getElementById('oportunidadesView').classList.add('active');
            renderPipeline();
            break;
        case 'reportes':
            document.getElementById('reportesView').classList.add('active');
            renderReports();
            break;
    }
}

// Renderizar pipeline de oportunidades
async function renderPipeline() {
    const estados = ['nuevo', 'contactado', 'propuesta', 'negociacion', 'ganado', 'perdido'];
    
    estados.forEach(estado => {
        const container = document.querySelector(`.column-cards[data-estado="${estado}"]`);
        const oportunidadesEstado = oportunidadesData.filter(o => o.estado === estado);
        
        // Actualizar contador
        const column = document.querySelector(`.pipeline-column[data-estado="${estado}"]`);
        const counter = column.querySelector('.column-count');
        counter.textContent = oportunidadesEstado.length;
        
        if (oportunidadesEstado.length === 0) {
            container.innerHTML = '<p style="text-align: center; color: #95a5a6; padding: 1rem;">Sin servicios</p>';
            return;
        }
        
        container.innerHTML = oportunidadesEstado.map(op => {
            const cliente = chatsData.find(c => c.backendId === op.cliente_id);
            const clienteNombre = cliente ? cliente.nombre : 'Cliente desconocido';
            
            return `
                <div class="opportunity-card" data-id="${op.id}">
                    <div class="opportunity-card-header">
                        <span class="opportunity-title">${op.titulo}</span>
                        <span class="opportunity-value">$${formatNumber(op.valor)}</span>
                    </div>
                    <div class="opportunity-client">
                        <i class="fas fa-building"></i>
                        ${clienteNombre}
                    </div>
                    <span class="opportunity-probability">
                        <i class="fas fa-percentage"></i>
                        ${op.probabilidad}%
                    </span>
                </div>
            `;
        }).join('');
    });
}

// Renderizar reportes
async function renderReports() {
    try {
        const resumen = await fetchAPI('/api/reportes/resumen');
        const estadosDist = await fetchAPI('/api/reportes/oportunidades-por-estado');
        
        // Cargar clientes del backend para calcular estadísticas
        const clientes = await fetchAPI('/api/clientes');
        
        // Actualizar métricas principales
        document.getElementById('metricTotalClientes').textContent = resumen.total_clientes || 0;
        document.getElementById('metricOportunidadesActivas').textContent = resumen.oportunidades_activas || 0;
        document.getElementById('metricValorGanado').textContent = '$' + formatNumber(resumen.valor_ganado || 0) + ' COP';
        document.getElementById('metricValorPotencial').textContent = '$' + formatNumber(resumen.valor_potencial || 0) + ' COP';
        
        // Calcular tasa de conversión
        const totalOps = oportunidadesData.length;
        const ganadas = oportunidadesData.filter(o => o.estado === 'ganado').length;
        const tasaConversion = totalOps > 0 ? ((ganadas / totalOps) * 100).toFixed(1) : 0;
        document.getElementById('metricTasaConversion').textContent = tasaConversion + '%';
        
        // Calcular ticket promedio
        const ticketPromedio = ganadas > 0 ? (resumen.valor_ganado / ganadas) : 0;
        document.getElementById('metricTicketPromedio').textContent = '$' + formatNumber(ticketPromedio) + ' COP';
        
        // Renderizar distribución por estado
        const statusContainer = document.getElementById('statusDistribution');
        const estadosArray = Object.keys(estadosDist).map(estado => ({
            estado: estado.charAt(0).toUpperCase() + estado.slice(1),
            cantidad: estadosDist[estado].cantidad
        }));
        
        statusContainer.innerHTML = estadosArray.map(item => `
            <div class="status-item">
                <span class="status-item-label">${item.estado}</span>
                <span class="status-item-value">${item.cantidad}</span>
            </div>
        `).join('');
        
        // Stats de Afiliaciones - Calcular basado en fecha de registro
        const ahora = new Date();
        let nuevos = 0;
        let posibles = 0;
        let antiguos = 0;
        
        clientes.forEach(cliente => {
            const fechaRegistro = new Date(cliente.fecha_registro);
            const diasDesdeRegistro = Math.floor((ahora - fechaRegistro) / (1000 * 60 * 60 * 24));
            
            if (diasDesdeRegistro < 7) {
                nuevos++;
            } else if (diasDesdeRegistro >= 7 && diasDesdeRegistro <= 30) {
                posibles++;
            } else {
                antiguos++;
            }
        });
        
        document.getElementById('statNuevos').textContent = nuevos;
        document.getElementById('statPosibles').textContent = posibles;
        document.getElementById('statAntiguos').textContent = antiguos;
        
    } catch (error) {
        console.error('Error al cargar reportes:', error);
    }
}

// Formatear números con separadores de miles
function formatNumber(num) {
    return Number(num).toLocaleString('es-ES', {
        minimumFractionDigits: 0,
        maximumFractionDigits: 2
    });
}

// Crear nueva oportunidad
async function crearNuevaOportunidad() {
    if (chatsData.length === 0) {
        alert('⚠️ Primero debes tener empresas registradas');
        return;
    }
    
    const titulo = prompt('Título del servicio:');
    if (!titulo) return;
    
    const valor = prompt('Valor estimado (COP $):');
    if (!valor || isNaN(valor)) {
        alert('❌ El valor debe ser un número');
        return;
    }
    
    // Seleccionar cliente
    const clienteNombres = chatsData.map((c, i) => `${i + 1}. ${c.nombre}`).join('\n');
    const clienteIndex = prompt(`Selecciona un cliente:\n${clienteNombres}\n\nIngresa el número:`);
    
    if (!clienteIndex || isNaN(clienteIndex) || clienteIndex < 1 || clienteIndex > chatsData.length) {
        alert('❌ Selección inválida');
        return;
    }
    
    const cliente = chatsData[parseInt(clienteIndex) - 1];
    
    try {
        const nuevaOportunidad = {
            titulo: titulo,
            descripcion: 'Oportunidad creada desde WhatsApp CRM',
            valor: parseFloat(valor),
            estado: 'nuevo',
            probabilidad: 20,
            cliente_id: cliente.backendId
        };
        
        const resultado = await fetchAPI('/api/oportunidades', {
            method: 'POST',
            body: JSON.stringify(nuevaOportunidad)
        });
        
        await loadOportunidadesFromBackend();
        renderPipeline();
        
        alert('✅ Oportunidad creada exitosamente');
    } catch (error) {
        console.error('Error al crear oportunidad:', error);
        alert('❌ Error al crear la oportunidad');
    }
}

// Iniciar cuando el DOM esté listo
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
