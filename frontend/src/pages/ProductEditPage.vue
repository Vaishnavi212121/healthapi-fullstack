<template>
  <q-page class="q-pa-md">

    <div class="text-h5 q-mb-md">
      Edit Product
    </div>

    <q-form
      @submit="submitProduct"
      class="q-gutter-md"
    >

      <!-- SKU -->
      <q-input
        v-model="form.sku"
        label="SKU"
        outlined
        :rules="[
          val => !!val || 'SKU is required'
        ]"
      />

      <!-- Name -->
      <q-input
        v-model="form.name"
        label="Product Name"
        outlined
        :rules="[
          val => !!val || 'Product name is required'
        ]"
      />

      <!-- Description -->
      <q-input
        v-model="form.description"
        label="Description"
        outlined
        type="textarea"
      />

      <!-- Brand -->
      <q-input
        v-model="form.brand"
        label="Brand"
        outlined
      />

      <!-- Price -->
      <q-input
        v-model.number="form.price"
        label="Price"
        outlined
        type="number"
      />

      <!-- Quantity -->
      <q-input
        v-model.number="form.quantity"
        label="Quantity"
        outlined
        type="number"
      />

      <!-- Category -->
      <q-select
        v-model="form.category_id"
        :options="categoryStore.categories"
        option-label="name"
        option-value="id"
        emit-value
        map-options
        label="Category"
        outlined
        :loading="categoryStore.loading"
        @update:model-value="categoryChanged"
        :rules="[
          val => !!val || 'Category is required'
        ]"
      />

      <!-- Subcategory -->
      <q-select
        v-model="form.subcategory_id"
        :options="filteredSubcategories"
        option-label="name"
        option-value="id"
        emit-value
        map-options
        label="Subcategory"
        outlined
        :loading="subcategoryLoading"
        :disable="!form.category_id"
        :rules="[
          val => !!val || 'Subcategory is required'
        ]"
      />

      <!-- Status -->
      <q-select
        v-model="form.status"
        :options="['ACTIVE', 'INACTIVE']"
        label="Status"
        outlined
      />

      <!-- Buttons -->
      <q-btn
        type="submit"
        color="primary"
        label="Update Product"
        :loading="productStore.loading"
      />

      <q-btn
        flat
        label="Cancel"
        @click="goBack"
      />

    </q-form>

  </q-page>
</template>


<script setup>

import {
  reactive,
  ref,
  computed,
  onMounted
} from 'vue'

import {
  useRoute,
  useRouter
} from 'vue-router'

import { useProductStore } from '@/stores/product-store'
import { useCategoryStore } from '@/stores/category-store'
import { useAuthStore } from '@/stores/auth-store'


const router = useRouter()
const route = useRoute()

const productStore = useProductStore()
const categoryStore = useCategoryStore()
const authStore = useAuthStore()


const subcategories = ref([])
const subcategoryLoading = ref(false)


const form = reactive({

  sku: '',
  name: '',
  description: '',
  brand: '',

  price: 0,
  quantity: 0,

  category_id: null,
  subcategory_id: null,

  status: 'ACTIVE'

})


const filteredSubcategories = computed(() => {

  if (!form.category_id) {
    return []
  }

  return subcategories.value.filter(
    item => item.category_id === form.category_id
  )

})


async function fetchSubcategories() {

  subcategoryLoading.value = true

  try {

    const response = await fetch(
      'http://127.0.0.1:8000/subcategories',
      {
        headers: {
          Authorization:
            `${authStore.tokenType} ${authStore.accessToken}`
        }
      }
    )

    if (!response.ok) {
      throw new Error(
        'Failed to fetch subcategories'
      )
    }

    subcategories.value =
      await response.json()

  } catch (error) {

    console.error(
      'Failed to fetch subcategories:',
      error
    )

  } finally {

    subcategoryLoading.value = false

  }

}


function categoryChanged(newCategoryId) {

  if (
    form.subcategory_id &&
    !subcategories.value.some(
      item =>
        item.id === form.subcategory_id &&
        item.category_id === newCategoryId
    )
  ) {
    form.subcategory_id = null
  }

}


onMounted(async () => {

  await categoryStore.fetchCategories()

  await fetchSubcategories()

  const product =
    await productStore.fetchProduct(
      route.params.id
    )

  Object.assign(form, product)

})


async function submitProduct() {

  try {

    await productStore.editProduct(
      route.params.id,
      form
    )

    router.push('/products')

  } catch (error) {

    console.error(
      'Failed to update product:',
      error
    )

  }

}


function goBack() {

  router.push('/products')

}

</script>