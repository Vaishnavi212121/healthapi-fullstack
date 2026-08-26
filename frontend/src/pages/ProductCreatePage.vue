 <template>
  <q-page class="q-pa-md">

    <div class="text-h5 q-mb-md">
      Add Product
    </div>

    <q-form
      @submit="submitProduct"
      class="q-gutter-md"
    >

      <q-input
        v-model="form.sku"
        label="SKU"
        outlined
        :rules="[
          val => !!val || 'SKU is required'
        ]"
      />

      <q-input
        v-model="form.name"
        label="Product Name"
        outlined
        :rules="[
          val => !!val || 'Product name is required'
        ]"
      />

      <q-input
        v-model="form.brand"
        label="Brand"
        outlined
      />

      <q-input
        v-model="form.description"
        label="Description"
        outlined
        type="textarea"
      />

      <q-input
        v-model.number="form.price"
        label="Price"
        outlined
        type="number"
        :rules="[
          val => val > 0 || 'Price must be greater than 0'
        ]"
      />

      <q-input
        v-model.number="form.quantity"
        label="Quantity"
        outlined
        type="number"
        :rules="[
          val => val >= 0 || 'Quantity cannot be negative'
        ]"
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
        :options="statusOptions"
        label="Status"
        outlined
      />

      <div class="q-gutter-sm">

        <q-btn
          type="submit"
          color="primary"
          label="Create Product"
          :loading="productStore.loading"
        />

        <q-btn
          flat
          label="Cancel"
          @click="goBack"
        />

      </div>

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

import { useRouter } from 'vue-router'

import { useProductStore } from '@/stores/product-store'
import { useCategoryStore } from '@/stores/category-store'

import { useAuthStore } from '@/stores/auth-store'


const router = useRouter()

const productStore = useProductStore()
const categoryStore = useCategoryStore()
const authStore = useAuthStore()


const subcategories = ref([])
const subcategoryLoading = ref(false)


const statusOptions = [
  'ACTIVE',
  'INACTIVE'
]


const form = reactive({

  sku: '',
  name: '',
  brand: '',
  description: '',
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


function categoryChanged() {

  form.subcategory_id = null

}


async function submitProduct() {

  try {

    await productStore.addProduct({

      sku: form.sku,
      name: form.name,
      brand: form.brand,
      description: form.description,

      price: form.price,
      quantity: form.quantity,

      category_id: form.category_id,
      subcategory_id: form.subcategory_id,

      status: form.status

    })

    router.push('/products')

  } catch (error) {

    console.error(
      'Failed to create product:',
      error
    )

  }

}


function goBack() {

  router.push('/products')

}


onMounted(async () => {

  await categoryStore.fetchCategories()

  await fetchSubcategories()

})

</script>