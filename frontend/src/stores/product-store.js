import { defineStore } from 'pinia'

import {
  getProducts,
  getProduct,
  createProduct,
  updateProduct,
  deleteProduct
} from '@/services/product-service'


export const useProductStore = defineStore('product', {

  state: () => ({
    products: [],
    loading: false,
    error: null
  }),


  getters: {

    productCount: (state) => {
      return state.products.length
    }

  },


  actions: {

   async fetchProducts(filters = {}) {
  this.loading = true

  try {
    const params = new URLSearchParams()

    if (filters.search) {
      params.append('search', filters.search)
    }

    if (filters.category_id) {
      params.append('category_id', filters.category_id)
    }
    
    if (filters.subcategory_id) {
      params.append('subcategory_id',filters.subcategory_id)
    }
    
    if (filters.status) {
      params.append('status', filters.status)
    }

    const query = params.toString()

    this.products = await getProducts(query)

      } finally {

        this.loading = false

      }

    },


    async fetchProduct(id) {

      try {

        return await getProduct(id)

      } catch (error) {

        this.error = error.message
        throw error

      }

    },


    async addProduct(product) {

      this.loading = true
      this.error = null

      try {

        const newProduct = await createProduct(product)

        this.products.push(newProduct)

        return newProduct

      } catch (error) {

        this.error = error.message
        throw error

      } finally {

        this.loading = false

      }

    },


    async editProduct(id, product) {

      this.loading = true
      this.error = null

      try {

        const updatedProduct = await updateProduct(
          id,
          product
        )

        const index = this.products.findIndex(
          item => item.id === id
        )

        if (index !== -1) {
          this.products[index] = updatedProduct
        }

        return updatedProduct

      } catch (error) {

        this.error = error.message
        throw error

      } finally {

        this.loading = false

      }

    },


    async removeProduct(id) {

      this.loading = true
      this.error = null

      try {

        await deleteProduct(id)

        this.products = this.products.filter(
          item => item.id !== id
        )

      } catch (error) {

        this.error = error.message
        throw error

      } finally {

        this.loading = false

      }

    }

  }

})