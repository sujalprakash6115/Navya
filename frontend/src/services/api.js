import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://127.0.0.1:8000/api",
  timeout: 10000,
});

/**
 * List products with optional filters.
 * @param {Object} params
 * @param {string} [params.category]
 * @param {string} [params.gender] - Men | Women | Kids
 * @param {string} [params.search]
 * @param {number} [params.limit]
 * @param {number} [params.skip]
 */
export async function getProducts(params = {}) {
  const response = await api.get("/products", {
    params: { limit: 100, ...params },
  });
  const data = response.data;
  return Array.isArray(data) ? data : data.items || [];
}

/**
 * Fetch a single product by id.
 * @param {string} id
 */
export async function getProduct(id) {
  const response = await api.get(`/products/${id}`);
  return response.data;
}

export default api;
