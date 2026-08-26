import { defineStore } from 'pinia'
import {
  getCategories,
  getCategory,
  createCategory,
  updateCategory,
  deleteCategory
} from '@/services/category-service'


export const useCategoryStore = defineStore('category', {

  state: () => ({
    categories: [],
    loading: false,
    error: null
  }),


  getters: {

    categoryCount: (state) => {
      return state.categories.length
    }

  },


  actions: {

    async fetchCategories() {

      this.loading = true
      this.error = null

      try {

        this.categories = await getCategories()

      } catch (error) {

        this.error = error.message

      } finally {

        this.loading = false

      }

    },


    async fetchCategory(id) {

      try {

        return await getCategory(id)

      } catch (error) {

        this.error = error.message
        throw error

      }

    },


    async addCategory(category) {

      try {

        const newCategory = await createCategory(category)

        this.categories.push(newCategory)

        return newCategory

      } catch (error) {

        this.error = error.message
        throw error

      }

    },


    async editCategory(id, category) {

      try {

        const updatedCategory = await updateCategory(
          id,
          category
        )

        const index = this.categories.findIndex(
          item => item.id === id
        )

        if (index !== -1) {
          this.categories[index] = updatedCategory
        }

        return updatedCategory

      } catch (error) {

        this.error = error.message
        throw error

      }

    },


    async removeCategory(id) {

      try {

        await deleteCategory(id)

        this.categories = this.categories.filter(
          item => item.id !== id
        )

      } catch (error) {

        this.error = error.message
        throw error

      }

    }

  }

})