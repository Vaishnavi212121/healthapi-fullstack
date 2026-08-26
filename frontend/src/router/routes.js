const routes = [

  {
    path: '/',
    component: () =>
      import('@/layouts/MainLayout.vue'),

    children: [

      {
        path: '',
        component: () =>
          import('@/pages/IndexPage.vue')
      },

      {
        path: 'register',
        component: () =>
          import('@/pages/RegisterPage.vue')
      },

      {
        path: 'login',
        component: () =>
          import('@/pages/LoginPage.vue')
      },

      {
        path: 'change-password',
        component: () =>
          import('@/pages/ChangePasswordPage.vue'),

        meta: {
          requiresAuth: true
        }
      },


      // Dashboard
      {
        path: 'dashboard',
        component: () =>
          import('@/pages/DashboardPage.vue'),

        meta: {
          requiresAuth: true
        }
      },


      // Products - USER + ADMIN
      {
        path: 'products',
        component: () =>
          import('@/pages/ProductListPage.vue'),

        meta: {
          requiresAuth: true
        }
      },


      // Create Product - ADMIN
      {
        path: 'products/create',
        component: () =>
          import('@/pages/ProductCreatePage.vue'),

        meta: {
          requiresAuth: true,
          requiresAdmin: true
        }
      },


      // Edit Product - ADMIN
      {
        path: 'products/edit/:id',
        component: () =>
          import('@/pages/ProductEditPage.vue'),

        meta: {
          requiresAuth: true,
          requiresAdmin: true
        }
      },


      // Categories - ADMIN
      {
        path: 'categories',
        component: () =>
          import('@/pages/CategoryPage.vue'),

        meta: {
          requiresAuth: true,
          requiresAdmin: true
        }
      },


      // Subcategories - ADMIN
      {
        path: 'subcategories',
        component: () =>
          import('@/pages/SubcategoryPage.vue'),

        meta: {
          requiresAuth: true,
          requiresAdmin: true
        }
      }

    ]
  },


  // 404
  {
    path: '/:catchAll(.*)*',
    component: () =>
      import('@/pages/ErrorNotFound.vue')
  }

]

export default routes