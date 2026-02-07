const readline = require('readline');
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

async function main() {
  console.log('=== Eazy Advanced Test (Phase 7) ===');
  console.log('1. Testing Else Clause');
  let age = 15;
  if (age >= 18) {
    console.log('You are an adult');
  } else {
    console.log('You are NOT an adult');
  }
  console.log('');
  console.log('2. Testing While Loop & Comparisons');
  let x = 1;
  while (x <= 5) {
    console.log('Number:', x);
    x = (x + 1);
  }
  console.log('');
  console.log('3. Testing Different From');
  let secret = 'apple';
  let guess = 'orange';
  if (guess !== secret) {
    console.log('Safe! Guess is DIFFERENT FROM secret.');
  } else {
    console.log('Error! Guess should be different.');
  }
  console.log('');
  console.log('=== Phase 7 Tests Complete ===');
}

main().then(() => rl.close());