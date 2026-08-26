import { useAuthStore } from '@/stores/auth-store'

const API_URL = 'http://127.0.0.1:8000/products'

function getHeaders() {
  const authStore = useAuthStore()

  return {
    'Content-Type': 'application/json',
    Authorization: `${authStore.tokenType} ${authStore.accessToken}`
  }
}


export async function getProducts(query = '') {
  const response = await fetch(
    `${API_URL}${query ? `?${query}` : ''}`,
    {
      headers: getHeaders()
    }
  )

  if (!response.ok) {
    throw new Error('Failed to fetch products')
  }

  return response.json()
}


export async function getProduct(id) {
  const response = await fetch(`${API_URL}/${id}`, {
    headers: getHeaders()
  })

  if (!response.ok) {
    throw new Error('Failed to fetch product')
  }

  return response.json()
}


export async function createProduct(product) {
  const response = await fetch(API_URL, {
    method: 'POST',
    headers: getHeaders(),
    body: JSON.stringify(product)
  })

  if (!response.ok) {
    throw new Error('Failed to create product')
  }

  return response.json()
}


export async function updateProduct(id, product) {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'PUT',
    headers: getHeaders(),
    body: JSON.stringify(product)
  })

  if (!response.ok) {
    throw new Error('Failed to update product')
  }

  return response.json()
}


export async function deleteProduct(id) {
  const response = await fetch(`${API_URL}/${id}`, {
    method: 'DELETE',
    headers: getHeaders()
  })

  if (!response.ok) {
    throw new Error('Failed to delete product')
  }

  return response.json()
}