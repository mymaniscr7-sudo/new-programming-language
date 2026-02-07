const readline = require('readline');
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

async function main() {
  console.log('Welcome to Eazy!');
  // Input: name
  const name = await new Promise(resolve => {
    rl.question('What is your name? ', answer => {
      const num = parseFloat(answer);
      resolve(isNaN(num) ? answer : num);
    });
  });
  console.log('Hello', name);
  let age = 20;
  console.log('My age is', age);
  let next_age = (age + 1);
  console.log('Next year I will be', next_age);
  let double_age = (age * 2);
  console.log('Double my age is', double_age);
}

main().then(() => rl.close());