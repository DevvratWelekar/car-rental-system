function initializeVehicleFiltering() {
  const grid = document.querySelector('.rn-fleet-grid');
  if (!grid) return;

  const cards = Array.from(grid.querySelectorAll('.rn-fleet-card'));
  const search = document.getElementById('vehicleSearch');
  const price = document.getElementById('priceFilter');

  function applyFilters() {
    const term = search ? search.value.trim().toLowerCase() : '';
    const range = price ? price.value : 'all';
    let visibleCount = 0;

    cards.forEach((card) => {
      const name = card.dataset.name || '';
      const dailyRate = Number(card.dataset.price || 0);
      const matchesName = name.includes(term);
      const matchesPrice = range === 'all'
        || (range === 'budget' && dailyRate < 3000)
        || (range === 'mid' && dailyRate >= 3000 && dailyRate <= 6000)
        || (range === 'premium' && dailyRate > 6000);

      card.hidden = !(matchesName && matchesPrice);
      if (!card.hidden) visibleCount += 1;
    });

    const count = document.getElementById('resultCount');
    if (count) {
      count.textContent = `Showing ${visibleCount} vehicle${visibleCount === 1 ? '' : 's'}`;
    }

    let emptyState = grid.querySelector('.rn-filter-empty');
    if (visibleCount === 0 && cards.length > 0) {
      if (!emptyState) {
        emptyState = document.createElement('p');
        emptyState.className = 'rn-filter-empty';
        emptyState.textContent = 'No cars match those filters. Try a different search.';
        grid.appendChild(emptyState);
      }
    } else if (emptyState) {
      emptyState.remove();
    }
  }

  if (search) search.addEventListener('input', applyFilters);
  if (price) price.addEventListener('change', applyFilters);
  window.resetFilters = function resetFilters() {
    if (search) search.value = '';
    if (price) price.value = 'all';
    applyFilters();
  };

  applyFilters();
}

document.addEventListener('DOMContentLoaded', initializeVehicleFiltering);
