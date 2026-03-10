# webapp Build Optimization

We reduced Angular build time by consolidating PrimeNG imports into a shared module.

We removed circular lazy loading in app-routing.module.ts which eliminated a 22MB duplicate chunk.

HMR improved from 120 seconds to under 10 seconds.