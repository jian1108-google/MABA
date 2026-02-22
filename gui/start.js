#!/usr/bin/env node

const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

console.log('🏗️  MABA Frontend Setup');
console.log('==================================================');

// Check if Node.js is installed
function checkNodeVersion() {
    const nodeVersion = process.version;
    const majorVersion = parseInt(nodeVersion.slice(1).split('.')[0]);
    
    if (majorVersion < 18) {
        console.log('❌ Node.js 18+ is required');
        console.log(`   Current version: ${nodeVersion}`);
        console.log('   Please install Node.js 18+ from https://nodejs.org/');
        process.exit(1);
    }
    
    console.log(`✅ Node.js ${nodeVersion} detected`);
}

// Check if package.json exists
function checkPackageJson() {
    const packagePath = path.join(__dirname, 'package.json');
    if (!fs.existsSync(packagePath)) {
        console.log('❌ package.json not found');
        console.log('   Please run this script from the gui directory');
        process.exit(1);
    }
    console.log('✅ package.json found');
}

// Create .env.local if it doesn't exist
function createEnvFile() {
    const envPath = path.join(__dirname, '.env.local');
    const envExamplePath = path.join(__dirname, 'env.example');
    
    if (!fs.existsSync(envPath) && fs.existsSync(envExamplePath)) {
        fs.copyFileSync(envExamplePath, envPath);
        console.log('✅ Created .env.local from template');
    } else if (fs.existsSync(envPath)) {
        console.log('✅ .env.local already exists');
    } else {
        console.log('⚠️  No env.example found, creating basic .env.local');
        const basicEnv = `# MABA Frontend Environment Variables
VITE_API_BASE_URL=http://localhost:8001
VITE_APP_NAME=MABA - Multi-Agent Builder App
VITE_APP_VERSION=1.0.0

# Optional: AI Features
# GEMINI_API_KEY=your_gemini_api_key_here
`;
        fs.writeFileSync(envPath, basicEnv);
    }
}

// Install dependencies
function installDependencies() {
    return new Promise((resolve, reject) => {
        console.log('📦 Installing dependencies...');
        
        const npm = spawn('npm', ['install'], {
            stdio: 'inherit',
            shell: true
        });
        
        npm.on('close', (code) => {
            if (code === 0) {
                console.log('✅ Dependencies installed successfully');
                resolve();
            } else {
                console.log('❌ Failed to install dependencies');
                reject(new Error(`npm install failed with code ${code}`));
            }
        });
        
        npm.on('error', (error) => {
            console.log('❌ Failed to start npm install');
            reject(error);
        });
    });
}

// Start development server
function startDevServer() {
    const os = require('os');
    const networkInterfaces = os.networkInterfaces();
    let localIp = 'localhost';
    
    // Find local IP address
    for (const interfaceName in networkInterfaces) {
        const addresses = networkInterfaces[interfaceName];
        for (const address of addresses) {
            if (address.family === 'IPv4' && !address.internal) {
                localIp = address.address;
                break;
            }
        }
        if (localIp !== 'localhost') break;
    }
    
    console.log('🚀 Starting MABA Frontend...');
    console.log('📡 Frontend will be available at: http://localhost:3000');
    if (localIp !== 'localhost') {
        console.log(`📱 Network access: http://${localIp}:3000`);
        console.log('   (Use this URL on mobile devices on the same network)');
    }
    console.log('🔗 Make sure MABA Backend is running on: http://localhost:8001');
    console.log('🛑 Press Ctrl+C to stop the server');
    console.log('--------------------------------------------------');
    
    const npm = spawn('npm', ['run', 'dev'], {
        stdio: 'inherit',
        shell: true
    });
    
    npm.on('close', (code) => {
        console.log(`\n🛑 Frontend server stopped with code ${code}`);
    });
    
    npm.on('error', (error) => {
        console.log(`\n❌ Frontend server failed to start: ${error.message}`);
        process.exit(1);
    });
    
    // Handle Ctrl+C
    process.on('SIGINT', () => {
        console.log('\n🛑 Stopping frontend server...');
        npm.kill('SIGINT');
        process.exit(0);
    });
}

// Main function
async function main() {
    try {
        checkNodeVersion();
        checkPackageJson();
        createEnvFile();
        
        // Check if node_modules exists
        const nodeModulesPath = path.join(__dirname, 'node_modules');
        if (!fs.existsSync(nodeModulesPath)) {
            await installDependencies();
        } else {
            console.log('✅ Dependencies already installed');
        }
        
        startDevServer();
    } catch (error) {
        console.log(`❌ Setup failed: ${error.message}`);
        process.exit(1);
    }
}

// Run if called directly
if (require.main === module) {
    main();
}

module.exports = { main };






