/**
 * NutriExpert Multilenguaje - Lógica del Cliente Web SPA
 * Sin emojis. Iconografía SVG vectorial estandarizada.
 * Comunicación asíncrona mediante API REST con FastAPI.
 */

// Estado global de la aplicación
const state = {
  catalogo: [],
  usuarioActual: {
    nombre: "Comensal",
    dieta: "vegetariano",
    tiempoMax: 30,
    despensa: ["pasta", "tomate", "queso", "huevo", "papa", "cebolla", "espinaca", "albahaca"]
  },
  ultimoResultado: null
};

// Base de datos maestra de todos los insumos disponibles clasificados por categoría
const ALL_CATALOG_INGREDIENTS = [
  // Granos, Pastas y Harinas
  { id: "pasta", label: "Pasta / Fideos", categoria: "Granos y Pastas" },
  { id: "arroz", label: "Arroz", categoria: "Granos y Pastas" },
  { id: "quinua", label: "Quinua", categoria: "Granos y Pastas" },
  { id: "pan", label: "Pan", categoria: "Granos y Pastas" },
  { id: "avena", label: "Avena en hojuelas", categoria: "Granos y Pastas" },

  // Carnes, Aves y Pescados
  { id: "carne", label: "Carne de res", categoria: "Carnes" },
  { id: "pollo", label: "Pollo", categoria: "Carnes" },
  { id: "pescado", label: "Pescado fresco", categoria: "Pescados y Mariscos" },
  { id: "atun", label: "Atún", categoria: "Pescados y Mariscos" },
  { id: "tofu", label: "Tofu", categoria: "Proteínas Vegetales" },

  // Lácteos y Huevos
  { id: "huevo", label: "Huevo", categoria: "Lácteos y Huevos" },
  { id: "queso", label: "Queso fresco", categoria: "Lácteos y Huevos" },
  { id: "leche", label: "Leche", categoria: "Lácteos y Huevos" },

  // Legumbres
  { id: "lentejas", label: "Lentejas", categoria: "Legumbres" },
  { id: "arveja", label: "Arveja", categoria: "Legumbres" },
  { id: "garbanzos", label: "Garbanzos", categoria: "Legumbres" },
  { id: "frejoles", label: "Frejoles", categoria: "Legumbres" },

  // Verduras y Hortalizas
  { id: "tomate", label: "Tomate", categoria: "Verduras" },
  { id: "cebolla", label: "Cebolla", categoria: "Verduras" },
  { id: "papa", label: "Papa", categoria: "Verduras" },
  { id: "camote", label: "Camote", categoria: "Verduras" },
  { id: "zanahoria", label: "Zanahoria", categoria: "Verduras" },
  { id: "espinaca", label: "Espinaca", categoria: "Verduras" },
  { id: "albahaca", label: "Albahaca", categoria: "Verduras" },
  { id: "palta", label: "Palta (Aguacate)", categoria: "Verduras" },
  { id: "aji_amarillo", label: "Ají amarillo", categoria: "Verduras" },
  { id: "choclo", label: "Choclo", categoria: "Verduras" },
  { id: "brocoli", label: "Brócoli", categoria: "Verduras" },
  { id: "zapallo", label: "Zapallo", categoria: "Verduras" },
  { id: "champiñones", label: "Champiñones / Setas", categoria: "Verduras" },
  { id: "coliflor", label: "Coliflor", categoria: "Verduras" },
  { id: "esparragos", label: "Espárragos", categoria: "Verduras" },
  { id: "pepino", label: "Pepino", categoria: "Verduras" },
  { id: "lechuga", label: "Lechuga", categoria: "Verduras" },
  { id: "culantro", label: "Culantro / Cilantro", categoria: "Hierbas" },
  { id: "perejil", label: "Perejil", categoria: "Hierbas" },

  // Frutas y Cítricos
  { id: "limon", label: "Limón", categoria: "Frutas y Cítricos" },
  { id: "manzana", label: "Manzana", categoria: "Frutas" },
  { id: "platano", label: "Plátano", categoria: "Frutas" },
  { id: "naranja", label: "Naranja", categoria: "Frutas y Cítricos" },

  // Condimentos, Aceites y Semillas
  { id: "sillao", label: "Sillao (Salsa de soya)", categoria: "Condimentos" },
  { id: "aceite", label: "Aceite vegetal / Oliva", categoria: "Condimentos" },
  { id: "ajo", label: "Ajo", categoria: "Condimentos" },
  { id: "jengibre", label: "Kión / Jengibre", categoria: "Condimentos" },
  { id: "oregano", label: "Orégano", categoria: "Condimentos" },
  { id: "chia", label: "Semillas de Chía", categoria: "Superalimentos" },
  { id: "sal", label: "Sal", categoria: "Condimentos" },
  { id: "pimienta", label: "Pimienta", categoria: "Condimentos" }
];

// Insumos frecuentes del catálogo para agregar con un clic
const COMMON_INGREDIENTS = [
  "pasta", "tomate", "queso", "huevo", "papa", "cebolla", "espinaca", "albahaca",
  "quinua", "palta", "limon", "lentejas", "zanahoria", "arroz", "sillao", "carne",
  "pollo", "pan", "aji_amarillo", "leche", "arveja", "pescado", "zapallo",
  "champiñones", "garbanzos", "aceite", "ajo", "oregano", "brocoli", "choclo"
];

// Nodos del DOM
const dom = {
  userDiet: document.getElementById("userDiet"),
  userTime: document.getElementById("userTime"),
  timeDisplay: document.getElementById("timeDisplay"),
  pantryChips: document.getElementById("pantryChips"),
  pantryCount: document.getElementById("pantryCount"),
  newIngredientInput: document.getElementById("newIngredientInput"),
  allIngredientsDatalist: document.getElementById("allIngredientsDatalist"),
  btnAddIngredient: document.getElementById("btnAddIngredient"),
  btnAddAllCatalog: document.getElementById("btnAddAllCatalog"),
  btnClearPantry: document.getElementById("btnClearPantry"),
  userForm: document.getElementById("userForm"),

  // Resultados
  recommendedGrid: document.getElementById("recommendedGrid"),
  weeklySchedule: document.getElementById("weeklySchedule"),
  missingGrid: document.getElementById("missingGrid"),
  badgeRecommended: document.getElementById("badgeRecommended"),
  badgeMissing: document.getElementById("badgeMissing"),
  catalogTableBody: document.getElementById("catalogTableBody"),
  catalogSearch: document.getElementById("catalogSearch")
};

// Inicialización de la aplicación
document.addEventListener("DOMContentLoaded", async () => {
  setupTabs();
  setupEventListeners();
  renderIngredientPicker();
  await loadInitialData();
  renderPantryChips();
  // Ejecutar automáticamente el perfil inicial
  await executeIntegratedPlan();
});

// Configuración de pestañas de navegación
function setupTabs() {
  const tabs = document.querySelectorAll(".nav-tab-btn");
  tabs.forEach(tab => {
    tab.addEventListener("click", () => {
      tabs.forEach(t => {
        t.classList.remove("active");
        t.setAttribute("aria-selected", "false");
      });
      document.querySelectorAll(".tab-section").forEach(p => p.classList.remove("active"));

      tab.classList.add("active");
      tab.setAttribute("aria-selected", "true");
      const targetPane = document.getElementById(tab.dataset.tab);
      if (targetPane) targetPane.classList.add("active");
    });
  });
}

// Configuración de eventos de formulario y controles
function setupEventListeners() {
  // Slider de tiempo en minutos
  dom.userTime.addEventListener("input", (e) => {
    dom.timeDisplay.textContent = `${e.target.value} min`;
    state.usuarioActual.tiempoMax = parseInt(e.target.value, 10);
  });

  dom.userTime.addEventListener("change", () => {
    executeIntegratedPlan();
  });

  // Selector de régimen dietario
  dom.userDiet.addEventListener("change", (e) => {
    state.usuarioActual.dieta = e.target.value;
    executeIntegratedPlan();
  });

  // Añadir insumo manual
  dom.btnAddIngredient.addEventListener("click", addIngredientFromInput);
  dom.newIngredientInput.addEventListener("keydown", (e) => {
    if (e.key === "Enter") {
      e.preventDefault();
      addIngredientFromInput();
    }
  });

  // Botón para añadir todos los insumos del catálogo
  if (dom.btnAddAllCatalog) {
    dom.btnAddAllCatalog.addEventListener("click", () => {
      COMMON_INGREDIENTS.forEach(ing => {
        agregarInsumoADespensa(ing);
      });
      renderPantryChips();
      executeIntegratedPlan();
    });
  }

  // Botón para vaciar despensa
  if (dom.btnClearPantry) {
    dom.btnClearPantry.addEventListener("click", () => {
      state.usuarioActual.despensa = [];
      renderPantryChips();
      executeIntegratedPlan();
    });
  }

  // Envío del formulario integrado
  dom.userForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    await executeIntegratedPlan();
  });

  // Buscador interactivo en el catálogo
  dom.catalogSearch.addEventListener("input", (e) => {
    const term = e.target.value.toLowerCase().trim();
    renderCatalogTable(term);
  });
}

// Carga inicial de datos del catálogo gastronómico
async function loadInitialData() {
  try {
    const resCatalogo = await fetch("/api/catalogo");
    if (resCatalogo.ok) {
      state.catalogo = await resCatalogo.json();
      renderCatalogTable();
      const badgeCat = document.getElementById("badgeCatalog");
      if (badgeCat) badgeCat.textContent = state.catalogo.length;
    }
  } catch (err) {
    console.error("Error al cargar datos desde la API REST:", err);
  }
}

// Normalizador inteligente de insumos (maneja tildes, espacios y sinónimos)
function normalizarInsumo(val) {
  if (!val) return "";
  let s = val.trim().toLowerCase();
  // Quitar tildes
  s = s.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  // Espacios y guiones a guión bajo
  s = s.replace(/[\s-]+/g, "_");

  const sinonimos = {
    "fideos": "pasta",
    "fideo": "pasta",
    "tallarines": "pasta",
    "spaghetti": "pasta",
    "aguacate": "palta",
    "salsa_de_soya": "sillao",
    "soya": "sillao",
    "carne_de_res": "carne",
    "res": "carne",
    "pechuga_de_pollo": "pollo",
    "aji": "aji_amarillo",
    "kion": "jengibre",
    "cilantro": "culantro",
    "batata": "camote",
    "setas": "champiñones",
    "hongos": "champiñones",
    "calabaza": "zapallo",
    "mazorca": "choclo",
    "maiz": "choclo",
    "aceite_de_oliva": "aceite",
    "oliva": "aceite"
  };
  return sinonimos[s] || s;
}

// Verifica si un insumo forma parte de las recetas del catálogo
function esInsumoDelCatalogo(ing) {
  const norm = normalizarInsumo(ing);
  if (state.catalogo && state.catalogo.length > 0) {
    return state.catalogo.some(p => (p.requeridos || []).some(r => normalizarInsumo(r) === norm));
  }
  return COMMON_INGREDIENTS.some(ci => normalizarInsumo(ci) === norm);
}

// Agrega un insumo a la despensa de forma segura evitando duplicados
function agregarInsumoADespensa(insumoTexto) {
  const norm = normalizarInsumo(insumoTexto);
  if (!norm) return;
  const existe = state.usuarioActual.despensa.some(i => normalizarInsumo(i) === norm);
  if (!existe) {
    state.usuarioActual.despensa.push(norm);
    renderPantryChips();
  }
}

// Genera las opciones del autocompletado datalist con el catálogo completo
function renderIngredientPicker() {
  if (!dom.allIngredientsDatalist) return;

  dom.allIngredientsDatalist.innerHTML = "";
  ALL_CATALOG_INGREDIENTS.forEach(item => {
    const optLabel = document.createElement("option");
    optLabel.value = item.label;
    dom.allIngredientsDatalist.appendChild(optLabel);

    if (item.id !== item.label.toLowerCase()) {
      const optId = document.createElement("option");
      optId.value = item.id;
      dom.allIngredientsDatalist.appendChild(optId);
    }
  });
}

// Renderizado de chips de ingredientes de despensa
function renderPantryChips() {
  dom.pantryChips.innerHTML = "";
  const lista = state.usuarioActual.despensa;
  dom.pantryCount.textContent = `${lista.length} insumo${lista.length === 1 ? '' : 's'}`;

  if (lista.length === 0) {
    dom.pantryChips.innerHTML = `
      <span style="color:var(--slate-400);font-size:0.75rem;padding:0.4rem;font-weight:500;">
        Despensa vacía. Busca o escribe ingredientes abajo para agregarlos.
      </span>`;
    return;
  }

  lista.forEach((ing, index) => {
    const esConocido = esInsumoDelCatalogo(ing);
    const chip = document.createElement("span");
    chip.className = `chip-tag ${esConocido ? '' : 'chip-unrecognized'}`;
    if (!esConocido) {
      chip.title = "Insumo añadido. Nota: Este ingrediente no forma parte de las recetas del catálogo actual.";
    }
    chip.innerHTML = `
      <span>${escapeHtml(ing)}</span>
      <button type="button" class="chip-btn-remove" title="Eliminar insumo" data-index="${index}">
        <svg class="ui-icon" width="12" height="12"><use href="#icon-x"></use></svg>
      </button>
    `;
    chip.querySelector(".chip-btn-remove").addEventListener("click", () => {
      state.usuarioActual.despensa.splice(index, 1);
      renderPantryChips();
      executeIntegratedPlan();
    });
    dom.pantryChips.appendChild(chip);
  });
}

// Añadir ingrediente desde el input manual
function addIngredientFromInput() {
  const val = dom.newIngredientInput.value;
  if (val && val.trim()) {
    const partes = val.split(",").map(p => p.trim()).filter(Boolean);
    partes.forEach(p => {
      // Buscar si coincide con el label de algún insumo registrado
      const encontrado = ALL_CATALOG_INGREDIENTS.find(item =>
        item.label.toLowerCase() === p.toLowerCase() ||
        item.id.toLowerCase() === p.toLowerCase()
      );
      const insumoFinal = encontrado ? encontrado.id : normalizarInsumo(p);
      agregarInsumoADespensa(insumoFinal);
    });
    dom.newIngredientInput.value = "";
    renderPantryChips();
    executeIntegratedPlan();
  }
}

// Ejecución del Flujo Integrado (Scala + Prolog + Python)
async function executeIntegratedPlan() {
  setLoadingState(true);
  try {
    const payload = {
      nombre: state.usuarioActual.nombre,
      dieta: state.usuarioActual.dieta,
      tiempoMax: state.usuarioActual.tiempoMax,
      despensa: state.usuarioActual.despensa
    };

    const res = await fetch("/api/recomendar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    if (!res.ok) throw new Error("Error en la respuesta del servidor API");

    const data = await res.json();
    state.ultimoResultado = data;
    renderResults(data);
  } catch (err) {
    console.error("Error al ejecutar flujo integrado:", err);
    alert("Error de comunicación con el integrador: " + err.message);
  } finally {
    setLoadingState(false);
  }
}

// Renderizado integral de resultados
function renderResults(data) {
  // 1. Platillos Recomendados
  dom.recommendedGrid.innerHTML = "";
  dom.badgeRecommended.textContent = data.platillos_recomendados.length;

  if (data.platillos_recomendados.length === 0) {
    dom.recommendedGrid.innerHTML = `
      <div class="state-empty" style="grid-column: 1 / -1;">
        <div class="state-empty-icon">
          <svg class="ui-icon" width="40" height="40"><use href="#icon-alert"></use></svg>
        </div>
        <h4>No se identificaron recetas viables</h4>
        <p>Ningún platillo cumple simultáneamente con tu dieta (${data.usuario.dieta}), el límite de ${data.usuario.tiempoMax} min y los insumos de tu despensa.</p>
      </div>
    `;
  } else {
    data.platillos_recomendados.forEach(p => {
      const card = document.createElement("div");
      card.className = "dish-card";
      
      const checkItems = (p.requeridos || []).map(r => `
        <span class="check-item">
          <svg class="ui-icon" width="12" height="12"><use href="#icon-check"></use></svg>
          <span>${escapeHtml(r)}</span>
        </span>
      `).join("");

      card.innerHTML = `
        <div>
          <div class="dish-top-bar">
            <h4 class="dish-name">${escapeHtml(p.nombre)}</h4>
            <span class="time-pill">
              <svg class="ui-icon" width="12" height="12"><use href="#icon-clock"></use></svg>
              <span>${p.tiempo} min</span>
            </span>
          </div>
          <div class="tags-row">
            <span class="tag-badge tag-${p.tipo}">${escapeHtml(p.tipo)}</span>
            ${p.sinGluten ? '<span class="gluten-pill gluten-free"><svg class="ui-icon" width="12" height="12"><use href="#icon-gluten-free"></use></svg> Sin Gluten</span>' : ''}
            ${p.bajoGlucosa ? '<span class="glucose-pill">Bajo en Glucosa</span>' : ''}
          </div>
        </div>
        <div class="dish-ingredients-box">
          <span class="ingredients-label">Insumos verificados en despensa:</span>
          <div class="ingredient-checklist">${checkItems}</div>
        </div>
      `;
      dom.recommendedGrid.appendChild(card);
    });
  }

  // 3. Menú Semanal (Lunes a Domingo)
  dom.weeklySchedule.innerHTML = "";
  if (data.menu_semanal && data.menu_semanal.length > 0) {
    data.menu_semanal.forEach(diaItem => {
      const dayCard = document.createElement("div");
      dayCard.className = "calendar-day-card";
      dayCard.innerHTML = `
        <div class="day-caption">${escapeHtml(diaItem.dia)}</div>
        <div class="day-recipe-name">${escapeHtml(diaItem.platillo)}</div>
        <span class="day-status-pill">Receta asignada</span>
      `;
      dom.weeklySchedule.appendChild(dayCard);
    });
  } else {
    dom.weeklySchedule.innerHTML = `
      <p style="color:var(--slate-500);grid-column:1/-1;text-align:center;padding:2rem;">
        No es posible estructurar un menú semanal sin recomendaciones activas.
      </p>`;
  }

  // 4. Lista de Compras (Platillos casi posibles)
  dom.missingGrid.innerHTML = "";
  dom.badgeMissing.textContent = data.platillos_faltantes.length;

  if (data.platillos_faltantes.length === 0) {
    dom.missingGrid.innerHTML = `
      <div class="state-empty" style="grid-column: 1 / -1;">
        <div class="state-empty-icon" style="color:var(--primary-600);">
          <svg class="ui-icon" width="40" height="40"><use href="#icon-check"></use></svg>
        </div>
        <h4>Despensa al 100% de Suficiencia</h4>
        <p>No se registran platillos compatibles pendientes por adquisición de ingredientes.</p>
      </div>
    `;
  } else {
    data.platillos_faltantes.forEach(item => {
      const card = document.createElement("div");
      card.className = "missing-card";
      const chipsFaltantes = item.faltantes.map(f => `
        <span class="missing-pill">
          <svg class="ui-icon" width="12" height="12"><use href="#icon-plus"></use></svg>
          <span>${escapeHtml(f)}</span>
        </span>
      `).join("");

      card.innerHTML = `
        <h4 class="missing-card-title">${escapeHtml(item.platillo)}</h4>
        <p class="missing-card-desc">Compatible con tu perfil (${item.tiempo} min). Para cocinarlo, debes comprar:</p>
        <div class="missing-pills-wrap">${chipsFaltantes}</div>
      `;
      dom.missingGrid.appendChild(card);
    });
  }
}

// Renderizado de tabla del Catálogo
function renderCatalogTable(filterTerm = "") {
  dom.catalogTableBody.innerHTML = "";
  const filtrados = state.catalogo.filter(p => {
    if (!filterTerm) return true;
    const matchName = p.nombre.toLowerCase().includes(filterTerm);
    const matchType = p.tipo.toLowerCase().includes(filterTerm);
    const matchIng = (p.requeridos || []).some(i => i.toLowerCase().includes(filterTerm));
    return matchName || matchType || matchIng;
  });

  if (filtrados.length === 0) {
    dom.catalogTableBody.innerHTML = `
      <tr>
        <td colspan="5" style="text-align:center;color:var(--slate-500);padding:2rem;">
          No se encontraron recetas que coincidan con la búsqueda.
        </td>
      </tr>`;
    return;
  }

  filtrados.forEach(p => {
    const tr = document.createElement("tr");
    const glutenTag = p.sinGluten
      ? '<span class="gluten-pill gluten-free"><svg class="ui-icon" width="12" height="12"><use href="#icon-gluten-free"></use></svg> Sin Gluten</span>'
      : '<span class="gluten-pill gluten-contains">Con Gluten</span>';
    const glucosaTag = p.bajoGlucosa
      ? '<span class="glucose-pill">Bajo en Glucosa</span>'
      : '';

    tr.innerHTML = `
      <td><strong style="color:var(--slate-900);font-weight:700;">${escapeHtml(p.nombre)}</strong></td>
      <td><span class="tag-badge tag-${p.tipo}">${escapeHtml(p.tipo)}</span></td>
      <td><div class="cell-diet-tags">${glutenTag}${glucosaTag}</div></td>
      <td><span style="font-weight:700;color:var(--slate-700);font-family:var(--font-mono);">${p.tiempo} min</span></td>
      <td><span style="color:var(--slate-600);">${escapeHtml((p.requeridos || []).join(", "))}</span></td>
    `;
    dom.catalogTableBody.appendChild(tr);
  });
}

function setLoadingState(isLoading) {
  const btn = document.getElementById("btnRunIntegrated");
  if (btn) {
    btn.disabled = isLoading;
    btn.style.opacity = isLoading ? "0.7" : "1";
    btn.innerHTML = isLoading
      ? '<svg class="ui-icon" width="18" height="18"><use href="#icon-clock"></use></svg> <span>Procesando ciclo multilenguaje...</span>'
      : '<svg class="ui-icon" width="20" height="20"><use href="#icon-bolt"></use></svg> <span>Generar Menú Semanal</span>';
  }
}

function escapeHtml(str) {
  if (!str) return "";
  return String(str)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#039;");
}
