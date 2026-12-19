// Text <-> 8-bit binary in the browser or Node.js (UTF-8 aware)
const textToBinary = (text) =>
  [...new TextEncoder().encode(text)]
    .map((b) => b.toString(2).padStart(8, "0"))
    .join(" ");

const binaryToText = (bits) =>
  new TextDecoder().decode(
    Uint8Array.from(bits.trim().split(/\s+/), (g) => parseInt(g, 2))
  );

console.log(textToBinary("Hi"));                    // 01001000 01101001
console.log(binaryToText("01001000 01101001"));     // Hi
