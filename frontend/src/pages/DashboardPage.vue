<template>
  <q-page class="q-pa-md">

    <div class="text-h5 q-mb-lg">
      Dashboard
    </div>

    <!-- Statistics -->
    <div class="row q-col-gutter-md">

      <!-- Products -->
      <div class="col-12 col-sm-6 col-md-3">
        <q-card class="q-pa-md">
          <div class="text-subtitle1">
            Products
          </div>

          <div class="text-h4 q-mt-sm">
            {{ products.length }}
          </div>
        </q-card>
      </div>


      <!-- Categories -->
      <div class="col-12 col-sm-6 col-md-3">
        <q-card class="q-pa-md">
          <div class="text-subtitle1">
            Categories
          </div>

          <div class="text-h4 q-mt-sm">
            {{ categories.length }}
          </div>
        </q-card>
      </div>


      <!-- Subcategories -->
      <div class="col-12 col-sm-6 col-md-3">
        <q-card class="q-pa-md">
          <div class="text-subtitle1">
            Subcategories
          </div>

          <div class="text-h4 q-mt-sm">
            {{ subcategories.length }}
          </div>
        </q-card>
      </div>


      <!-- Active Products -->
      <div class="col-12 col-sm-6 col-md-3">
        <q-card class="q-pa-md">
          <div class="text-subtitle1">
            Active Products
          </div>

          <div class="text-h4 q-mt-sm">
            {{ activeProducts }}
          </div>
        </q-card>
      </div>

    </div>


    <!-- Product Summary -->
    <q-card class="q-mt-lg">

      <q-card-section>
        <div class="text-h6">
          Product Summary
        </div>
      </q-card-section>

      <q-card-section>

        <q-table
          :rows="products"
          :columns="productColumns"
          row-key="id"
          :loading="loading"
        />

      </q-card-section>

    </q-card>

  </q-page>
</template>


<script setup>

import {
  ref,
  computed,
  onMounted
} from 'vue'

import { useAuthStore } from '@/stores/auth-store'


const authStore = useAuthStore()


const products = ref([])

const categories = ref([])

const subcategories = ref([])

const loading = ref(false)


const productColumns = [

  {
    name: 'name',
    label: 'Product',
    field: 'name',
    align: 'left'
  },

  {
    name: 'category',
    label: 'Category',
    field: 'category_name',
    align: 'left'
  },

  {
    name: 'subcategory',
    label: 'Subcategory',
    field: 'subcategory_name',
    align: 'left'
  },

  {
    name: 'price',
    label: 'Price',
    field: 'price',
    align: 'left'
  },

  {
    name: 'quantity',
    label: 'Quantity',
    field: 'quantity',
    align: 'left'
  },

  {
    name: 'status',
    label: 'Status',
    field: 'status',
    align: 'center'
  }

]


const activeProducts = computed(() => {

  return products.value.filter(
    product =>
      product.status === 'ACTIVE'
  ).length

})


async function fetchDashboardData() {

  loading.value = true

  try {

    const headers = {
      Authorization:
        `${authStore.tokenType} ${authStore.accessToken}`
    }


    const [
      productsResponse,
      categoriesResponse,
      subcategoriesResponse
    ] = await Promise.all([

      fetch(
        'http://127.0.0.1:8000/products',
        { headers }
      ),

      fetch(
        'http://127.0.0.1:8000/categories',
        { headers }
      ),

      fetch(
        'http://127.0.0.1:8000/subcategories',
        { headers }
      )

    ])


    if (
      !productsResponse.ok ||
      !categoriesResponse.ok ||
      !subcategoriesResponse.ok
    ) {

      throw new Error(
        'Failed to load dashboard data'
      )

    }


    products.value =
      await productsResponse.json()

    categories.value =
      await categoriesResponse.json()

    subcategories.value =
      await subcategoriesResponse.json()


  } catch (error) {

    console.error(
      'Failed to load dashboard:',
      error
    )

  } finally {

    loading.value = false

  }

}


onMounted(() => {

  fetchDashboardData()

})

</script>