import cookieParser from 'cookie-parser';
import express from 'express';
import helmet from 'helmet';
import type { AiClient } from './ai/client';
import { readSession } from './auth';
import type { Config } from './config';
import type { Db } from './db/database';
import { errorHandler } from './http';
import { adminRoutes, sampleRoutes } from './routes/admin';
import { applicationRoutes } from './routes/applications';
import { authRoutes } from './routes/auth';
import { reviewRoutes } from './routes/review';

export interface AppDeps {
  config: Config;
  db: Db;
  ai: AiClient;
  /** Called after a job is queued. With a worker in this process, it wakes the worker at once. */
  onQueued: () => void;
}

export function createApp(deps: AppDeps) {
  const app = express();
  app.disable('x-powered-by');
  app.use(helmet());
  app.use(express.json({ limit: '100kb' }));
  app.use(cookieParser());
  app.use(readSession(deps.config));

  app.get('/api/health', (_req, res) => {
    res.json({ ok: true, service: 'api' });
  });

  const api = express.Router();
  api.use(authRoutes(deps));
  api.use(applicationRoutes(deps));
  api.use(reviewRoutes(deps));
  api.use(adminRoutes(deps));
  api.use(sampleRoutes(deps));
  app.use('/api', api);

  app.use('/api', (_req, res) => {
    res.status(404).json({ error: { code: 'not_found', message: 'Route not found' } });
  });
  app.use(errorHandler);
  return app;
}
