<template>
  <q-layout view="lHh Lpr lFf">

    <q-header elevated>
      <q-toolbar>

        <q-btn
          flat
          dense
          round
          icon="menu"
          aria-label="Menu"
          @click="toggleLeftDrawer"
        />

        <q-toolbar-title>
          E-Commerce Admin
        </q-toolbar-title>

        <div v-if="authStore.username">
          {{ authStore.username }}
        </div>

      </q-toolbar>
    </q-header>


    <q-drawer
      v-model="leftDrawerOpen"
      show-if-above
      bordered
    >

      <q-list>

        <q-item-label header>
          E-Commerce
        </q-item-label>


        <!-- Dashboard -->
        <q-item
          clickable
          v-ripple
          to="/dashboard"
        >
          <q-item-section avatar>
            <q-icon name="dashboard" />
          </q-item-section>

          <q-item-section>
            Dashboard
          </q-item-section>
        </q-item>


        <!-- Products -->
        <q-item
          clickable
          v-ripple
          to="/products"
        >
          <q-item-section avatar>
            <q-icon name="inventory_2" />
          </q-item-section>

          <q-item-section>
            Products
          </q-item-section>
        </q-item>


        <!-- Categories -->
        <q-item
          v-if="authStore.role === 'ADMIN'"
          clickable
          v-ripple
          to="/categories"
        >
          <q-item-section avatar>
            <q-icon name="category" />
          </q-item-section>

          <q-item-section>
            Categories
          </q-item-section>
        </q-item>
        
        <q-item
          v-if="authStore.role === 'ADMIN'"
          clickable
          v-ripple
          to="/subcategories"
        >
          <q-item-section avatar>
          <q-icon name="account_tree" />
          </q-item-section>

          <q-item-section>
            Subcategories
          </q-item-section>
        </q-item>

        <q-separator class="q-my-md" />


        <!-- Logout -->
        <q-item
          clickable
          v-ripple
          @click="logout"
        >
          <q-item-section avatar>
            <q-icon name="logout" />
          </q-item-section>

          <q-item-section>
            Logout
          </q-item-section>
        </q-item>

      </q-list>

    </q-drawer>


    <q-page-container>
      <router-view />
    </q-page-container>

  </q-layout>
</template>


<script setup>

import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth-store'


const router = useRouter()

const authStore = useAuthStore()

const leftDrawerOpen = ref(false)


function toggleLeftDrawer() {
  leftDrawerOpen.value = !leftDrawerOpen.value
}


function logout() {

  authStore.logout()

  router.push('/login')

}

</script>