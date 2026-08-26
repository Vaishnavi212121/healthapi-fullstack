<template>
  <q-page class="q-pa-md">

    <div class="row items-center justify-between q-mb-md">
      <div class="text-h5">Subcategories</div>

      <q-btn
        v-if="authStore.role === 'ADMIN'"
        color="primary"
        label="Add Subcategory"
        @click="openCreate"
      />
    </div>

    <q-table
      title="Subcategory List"
      :rows="subcategories"
      :columns="columns"
      row-key="id"
      :loading="loading"
    >

      <template v-slot:body-cell-actions="props">
        <q-td :props="props">

          <q-btn
            v-if="authStore.role === 'ADMIN'"
            flat
            color="primary"
            label="Edit"
            @click="openEdit(props.row)"
          />

          <q-btn
            v-if="authStore.role === 'ADMIN'"
            flat
            color="negative"
            label="Delete"
            @click="removeSubcategory(props.row.id)"
          />

        </q-td>
      </template>

    </q-table>


    <q-dialog v-model="dialog">
      <q-card style="min-width: 450px">

        <q-card-section>
          <div class="text-h6">
            {{ editing ? 'Edit Subcategory' : 'Add Subcategory' }}
          </div>
        </q-card-section>

        <q-card-section>

          <q-input
            v-model="form.name"
            label="Subcategory Name"
            outlined
            class="q-mb-md"
          />

          <q-input
            v-model="form.description"
            label="Description"
            outlined
            type="textarea"
            class="q-mb-md"
          />

          <q-select
            v-model="form.category_id"
            :options="categoryStore.categories"
            option-label="name"
            option-value="id"
            emit-value
            map-options
            label="Category"
            outlined
          />

        </q-card-section>

        <q-card-actions align="right">

          <q-btn
            flat
            label="Cancel"
            v-close-popup
          />

          <q-btn
            color="primary"
            :label="editing ? 'Update' : 'Create'"
            @click="saveSubcategory"
            :loading="loading"
          />

        </q-card-actions>

      </q-card>
    </q-dialog>

  </q-page>
</template>


<script setup>

import { ref, reactive, onMounted } from 'vue'

import { useAuthStore } from '@/stores/auth-store'
import { useCategoryStore } from '@/stores/category-store'


const authStore = useAuthStore()
const categoryStore = useCategoryStore()


const subcategories = ref([])
const loading = ref(false)

const dialog = ref(false)
const editing = ref(false)
const editingId = ref(null)


const form = reactive({
  name: '',
  description: '',
  category_id: null
})


const columns = [
  {
    name: 'id',
    label: 'ID',
    field: 'id',
    align: 'left'
  },
  {
    name: 'name',
    label: 'Subcategory',
    field: 'name',
    align: 'left'
  },
  {
    name: 'category',
    label: 'Category',
    field: row => getCategoryName(row.category_id),
    align: 'left'
  },
  {
    name: 'description',
    label: 'Description',
    field: 'description',
    align: 'left'
  },
  {
    name: 'actions',
    label: 'Actions',
    field: 'actions',
    align: 'center'
  }
]


function getCategoryName(categoryId) {

  const category = categoryStore.categories.find(
    item => item.id === categoryId
  )

  return category ? category.name : 'Unknown'

}


async function fetchSubcategories() {

  loading.value = true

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
      throw new Error('Failed to fetch subcategories')
    }

    subcategories.value = await response.json()

  } catch (error) {

    console.error(
      'Failed to fetch subcategories:',
      error
    )

  } finally {

    loading.value = false

  }

}


onMounted(async () => {

  await categoryStore.fetchCategories()

  await fetchSubcategories()

})


function openCreate() {

  editing.value = false
  editingId.value = null

  form.name = ''
  form.description = ''
  form.category_id = null

  dialog.value = true

}


function openEdit(subcategory) {

  editing.value = true
  editingId.value = subcategory.id

  form.name = subcategory.name
  form.description = subcategory.description || ''
  form.category_id = subcategory.category_id

  dialog.value = true

}


async function saveSubcategory() {

  if (
    !form.name ||
    !form.category_id
  ) {
    return
  }


  try {

    const url = editing.value
      ? `http://127.0.0.1:8000/subcategories/${editingId.value}`
      : 'http://127.0.0.1:8000/subcategories'


    const response = await fetch(url, {

      method: editing.value
        ? 'PUT'
        : 'POST',

      headers: {
        'Content-Type': 'application/json',
        Authorization:
          `${authStore.tokenType} ${authStore.accessToken}`
      },

      body: JSON.stringify({
        name: form.name,
        description: form.description,
        category_id: form.category_id
      })

    })


    if (!response.ok) {
      throw new Error(
        'Subcategory operation failed'
      )
    }


    dialog.value = false

    await fetchSubcategories()

  } catch (error) {

    console.error(
      'Subcategory operation failed:',
      error
    )

  }

}


async function removeSubcategory(id) {

  if (
    !confirm(
      'Are you sure you want to delete this subcategory?'
    )
  ) {
    return
  }


  try {

    const response = await fetch(
      `http://127.0.0.1:8000/subcategories/${id}`,
      {
        method: 'DELETE',
        headers: {
          Authorization:
            `${authStore.tokenType} ${authStore.accessToken}`
        }
      }
    )


    if (!response.ok) {
      throw new Error(
        'Failed to delete subcategory'
      )
    }


    await fetchSubcategories()

  } catch (error) {

    console.error(
      'Failed to delete subcategory:',
      error
    )

  }

}

</script>