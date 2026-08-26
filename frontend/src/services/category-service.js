import { useAuthStore } from '@/stores/auth-store'

const API_URL = 'http://127.0.0.1:8000/categories'


function getHeaders() {
  const authStore = useAuthStore()

  if (!authStore.accessToken) {
    throw new Error('User is not authenticated')
  }

  return {
    'Content-Type': 'application/json',
    Authorization: `Bearer ${authStore.accessToken}`
  }
}


// Get all categories
export async function getCategories() {
  const response = await fetch(API_URL, {
    method: 'GET',
    headers: getHeaders()
  })

  if (!response.ok) {
    throw new Error('Failed to fetch categories')
  }

  return response.json()
}


// Get one category
export async function getCategory(id) {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'GET',
    headers: getHeaders()
  })

  if (!response.ok) {
    throw new Error('Failed to fetch category')
  }

  return response.json()
}


// Create category — ADMIN
export async function createCategory(category) {
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: getHeaders(),
    body: JSON.stringify(category)
  })

  if (!response.ok) {
    throw new Error('Failed to create category')
  }

  return response.json()
}


// Update category — ADMIN
export async function updateCategory(id, category) {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'PUT',
    headers: getHeaders(),
    body: JSON.stringify(category)
  })

  if (!response.ok) {
    throw new Error('Failed to update category')
  }

  return response.json()
}


// Delete category — ADMIN
export async function deleteCategory(id) {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'DELETE',
    headers: getHeaders()
  })

  if (!response.ok) {
    throw new Error('Failed to delete category')
  }

  return response.json()
}