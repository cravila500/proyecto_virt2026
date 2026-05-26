<template>
  <div class="container mt-5">
    <h2 class="text-center mb-4 fw-bold">Mi Wishlist</h2>

    <div class="card p-4 mb-5 shadow-sm">
      <form @submit.prevent="agregarDeseo">
        <div class="row g-3">
          <div class="col-md-5">
            <input v-model="nuevoDeseo.product_name" type="text" class="form-control" placeholder="Nombre del producto" required />
          </div>
          <div class="col-md-2">
            <input v-model="nuevoDeseo.price" type="number" step="0.01" class="form-control" placeholder="Precio ($)" required />
          </div>
          <div class="col-md-3">
            <input v-model="nuevoDeseo.url" type="url" class="form-control" placeholder="URL del producto (https://...)" />
          </div>
          <div class="col-md-2">
            <button type="submit" class="btn btn-primary w-100">Añadir</button>
          </div>
        </div>
      </form>
    </div>

    <div class="table-responsive card p-3 shadow-sm">
      <table class="table table-hover align-middle">
        <thead class="table-dark">
          <tr>
            <th>ID</th>
            <th>Producto</th>
            <th>Precio</th>
            <th>Enlace</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="item in wishlist" :key="item.product_id">
            <td>#{{ item.product_id }}</td>
            <td class="fw-bold">{{ item.product_name }}</td>
            <td class="text-success fw-semibold">${{ item.price.toFixed(2) }}</td>
            <td>
              <a v-if="item.url && item.url !== '#'" :href="item.url" target="_blank" class="btn btn-outline-secondary btn-sm">
                Ver Tienda 🔗
              </a>
              <span v-else class="text-muted small">Sin link</span>
            </td>
          </tr>
          <tr v-if="wishlist.length === 0">
            <td colspan="4" class="text-center text-muted py-3">No hay productos en tu lista aún.</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'App',
  data() {
    return {
      wishlist: [],
      nuevoDeseo: { product_name: '', price: '', url: '' }
    };
  },
  mounted() { this.obtenerWishlist(); },
  methods: {
    async obtenerWishlist() {
      try {
        const response = await axios.get('http://localhost:5000/api/wishlist');
        this.wishlist = response.data;
      } catch (error) { console.error("Error obteniendo datos", error); }
    },
    async agregarDeseo() {
      try {
        await axios.post('http://localhost:5000/api/wishlist', this.nuevoDeseo);
        this.nuevoDeseo = { product_name: '', price: '', url: '' };
        this.obtenerWishlist();
      } catch (error) { alert("Error al guardar el producto"); }
    }
  }
};
</script>

<style scoped>
@import url('https://cdn.jsdelivr.net/npm/bootstrap@5.3.2/dist/css/bootstrap.min.css');
</style>