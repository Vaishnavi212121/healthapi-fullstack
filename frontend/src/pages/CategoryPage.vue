<template>
  <q-page class="q-pa-md">

    <div class="row items-center justify-between q-mb-md">
      <div class="text-h5">Categories</div>

      <q-btn
        v-if="authStore.role === 'ADMIN'"
        color="primary"
        label="Add Category"
        @click="openCreate"
      />
    </div>

    <q-table
      title="Category List"
      :rows="categoryStore.categories"
      :columns="columns"
      row-key="id"
      :loading="categoryStore.loading"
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
            @click="removeCategory(props.row.id)"
          />

        </q-td>
      </template>

    </q-table>

    <q-dialog v-model="dialog">
      <q-card style="min-width: 400px">

        <q-card-section>
          <div class="text-h6">
            {{ editing ? 'Edit Category' : 'Add Category' }}
          </div>
        </q-card-section>

        <q-card-section>

          <q-input
            v-model="form.name"
            label="Category Name"
            outlined
            class="q-mb-md"
          />

          <q-input
            v-model="form.description"
            label="Description"
            outlined
            type="textarea"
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
            @click="saveCategory"
            :loading="categoryStore.loading"
          />

        </q-card-actions>

      </q-card>
    </q-dialog>

  </q-page>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'

import { useCategoryStore } from '@/stores/category-store'
import { useAuthStore } from '@/stores/auth-store'

const categoryStore = useCategoryStore()
const authStore = useAuthStore()

const dialog = ref(false)
const editing = ref(false)
const editingId = ref(null)

const form = reactive({
  name: '',
  description: ''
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
    label: 'Name',
    field: 'name',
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

onMounted(() => {
  categoryStore.fetchCategories()
})

function openCreate() {
  editing.value = false
  editingId.value = null

  form.name = ''
  form.description = ''

  dialog.value = true
}

function openEdit(category) {
  editing.value = true
  editingId.value = category.id

  form.name = category.name
  form.description = category.description || ''

  dialog.value = true
}

async function saveCategory() {
  if (!form.name) {
    return
  }

  try {

    if (editing.value) {
      await categoryStore.editCategory(
        editingId.value,
        {
          name: form.name,
          description: form.description
        }
      )
    } else {
      await categoryStore.addCategory({
        name: form.name,
        description: form.description
      })
    }

    dialog.value = false

    await categoryStore.fetchCategories()

  } catch (error) {
    console.error('Category operation failed:', error)
  }
}

async function removeCategory(id) {
  if (!confirm('Are you sure you want to delete this category?')) {
    return
  }

  try {
    await categoryStore.removeCategory(id)
    await categoryStore.fetchCategories()
  } catch (error) {
    console.error('Failed to delete category:', error)
  }
}
</script>