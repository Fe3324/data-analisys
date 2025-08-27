module.exports = {
  // Diretório raiz dos testes
  testEnvironment: 'jsdom',
  
  // Extensões de arquivo para incluir nos testes
  moduleFileExtensions: ['js', 'jsx', 'ts', 'tsx'],
  
  // Padrões para encontrar arquivos de teste
  testMatch: [
    '<rootDir>/src/**/__tests__/**/*.{js,jsx,ts,tsx}',
    '<rootDir>/src/**/*.{test,spec}.{js,jsx,ts,tsx}'
  ],
  
  // Diretórios a serem ignorados
  testPathIgnorePatterns: [
    '/node_modules/',
    '/dist/',
    '/build/'
  ],
  
  // Configurações de transformação
  transform: {
    '^.+\\.(js|jsx|ts|tsx)$': 'babel-jest',
  },
  
  // Configurações de módulos
  moduleNameMapping: {
    // Mapear imports de CSS para módulos vazios
    '\\.(css|less|scss|sass)$': 'identity-obj-proxy',
    
    // Mapear imports de arquivos estáticos
    '\\.(jpg|jpeg|png|gif|eot|otf|webp|svg|ttf|woff|woff2|mp4|webm|wav|mp3|m4a|aac|oga)$':
      '<rootDir>/src/__mocks__/fileMock.js',
  },
  
  // Configurações de setup
  setupFilesAfterEnv: [
    '<rootDir>/src/setupTests.js'
  ],
  
  // Configurações de cobertura
  collectCoverageFrom: [
    'src/**/*.{js,jsx,ts,tsx}',
    '!src/**/*.d.ts',
    '!src/index.js',
    '!src/serviceWorker.js',
  ],
  
  // Diretórios de cobertura
  coverageDirectory: 'coverage',
  
  // Configurações de ambiente
  testEnvironmentOptions: {
    url: 'http://localhost'
  },
  
  // Configurações de verbose
  verbose: true,
  
  // Configurações de timeout
  testTimeout: 10000,
  
  // Configurações de globals
  globals: {
    'ts-jest': {
      tsconfig: 'tsconfig.json'
    }
  }
};
