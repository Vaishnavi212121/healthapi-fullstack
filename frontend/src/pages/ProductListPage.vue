<template>
  <q-page class="q-pa-md">

    <!-- Header -->
    <div class="row items-center justify-between q-mb-md">
      <div class="text-h5">Products</div>

      <q-btn
        v-if="authStore.role === 'ADMIN'"
        color="primary"
        label="Add Product"
        @click="goToCreate"
      />
    </div>


    <!-- Product Filters -->
    <div class="row q-col-gutter-md q-mb-md">

      <!-- Search -->
      <div class="col-12 col-md-4">
        <q-input
          v-model="search"
          label="Search Product"
          outlined
          clearable
          @keyup.enter="applyFilters"
        />
      </div>


      <!-- Category -->
      <div class="col-12 col-md-3">
        <q-select
          v-model="selectedCategory"
          :options="categoryStore.categories"
          option-label="name"
          option-value="id"
          emit-value
          map-options
          label="Category"
          outlined
          clearable
          @update:model-value="categoryChanged"
        />
      </div>


      <!-- Subcategory -->
      <div class="col-12 col-md-3">
        <q-select
          v-model="selectedSubcategory"
          :options="filteredSubcategories"
          option-label="name"
          option-value="id"
          emit-value
          map-options
          label="Subcategory"
          outlined
          clearable
          :loading="subcategoryLoading"
          :disable="!selectedCategory"
        />
      </div>


      <!-- Status -->
      <div class="col-12 col-md-3">
        <q-select
          v-model="selectedStatus"
          :options="statusOptions"
          label="Status"
          outlined
          clearable
        />
      </div>


      <!-- Buttons -->
      <div class="col-12 col-md-2">

        <q-btn
          color="primary"
          label="Search"
          class="full-width"
          @click="applyFilters"
        />

        <q-btn
          flat
          label="Clear"
          class="full-width q-mt-sm"
          @click="clearFilters"
        />

      </div>

    </div>


    <!-- Product Table -->
    <q-table
      title="Product List"
      :rows="productStore.products"
      :columns="columns"
      row-key="id"
      :loading="productStore.loading"
    >

      <!-- Actions -->
      <template v-slot:body-cell-actions="props">

        <q-td :props="props">

          <q-btn
            v-if="authStore.role === 'ADMIN'"
            flat
            color="primary"
            label="Edit"
            @click="editProduct(props.row.id)"
          />

          <q-btn
            v-if="authStore.role === 'ADMIN'"
            flat
            color="negative"
            label="Delete"
            @click="removeProduct(props.row.id)"
          />

        </q-td>

      </template>

    </q-table>

  </q-page>
</template>


<script setup>

import {
  onMounted,
  ref,
  computed
} from 'vue'

import { useRouter } from 'vue-router'

import { useProductStore } from '@/stores/product-store'

import { useAuthStore } from '@/stores/auth-store'

import { useCategoryStore } from '@/stores/category-store'


const router = useRouter()

const productStore = useProductStore()

const authStore = useAuthStore()

const categoryStore = useCategoryStore()

//Filter State

const search = ref('')

const selectedCategory = ref(null)

const selectedSubcategory = ref(null)

const selectedStatus = ref(null)

// Subcategories
const subcategories = ref([])

const subcategoryLoading = ref(false)

// Status Options

const statusOptions = [
  'ACTIVE',
  'INACTIVE'
]

//Filter Subcategories Based On Category

const filteredSubcategories = computed(() => {

  if (!selectedCategory.value) {
    return subcategories.value
  }

  return subcategories.value.filter(
    item =>
      item.category_id ===
      selectedCategory.value
  )

})


//Table Columns
const columns = [

  {
    name: 'id',
    label: 'ID',
    field: 'id',
    align: 'left'
  },

  {
    name: 'sku',
    label: 'SKU',
    field: 'sku',
    align: 'left'
  },

  {
    name: 'name',
    label: 'Name',
    field: 'name',
    align: 'left'
  },

  {
    name: 'brand',
    label: 'Brand',
    field: 'brand',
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
  },

  {
    name: 'actions',
    label: 'Actions',
    field: 'actions',
    align: 'center'
  }

]

//Fetch Subcategories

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

//Page Load

onMounted(async () => {

  await categoryStore.fetchCategories()

  await fetchSubcategories()

  await applyFilters()

})


//Apply Filters

async function applyFilters() {

  await productStore.fetchProducts({

    search:
      search.value || undefined,

    category_id:
      selectedCategory.value || undefined,

    subcategory_id:
      selectedSubcategory.value || undefined,

    status:
      selectedStatus.value || undefined

  })

}

//Category Changed

function categoryChanged() {

  selectedSubcategory.value = null

}


//Clear Filters

function clearFilters() {

  search.value = ''

  selectedCategory.value = null

  selectedSubcategory.value = null

  selectedStatus.value = null

  applyFilters()

}


//Navigation

function goToCreate() {

  router.push('/products/create')

}


function editProduct(id) {

  router.push(
    `/products/edit/${id}`
  )

}

//Delete Product

async function removeProduct(id) {

  if (
    !confirm(
      'Are you sure you want to delete this product?'
    )
  ) {

    return

  }


  try {

    await productStore.removeProduct(id)

  } catch (error) {

    console.error(
      'Failed to delete product:',
      error
    )

  }

}

</script>